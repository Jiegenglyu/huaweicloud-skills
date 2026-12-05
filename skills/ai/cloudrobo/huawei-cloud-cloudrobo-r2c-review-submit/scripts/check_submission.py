"""Check review binding and Git mergeability before a requested GitHub PR."""

import argparse
import hashlib
import json
import re
import subprocess
from datetime import date
from pathlib import Path


TARGET = "huaweicloud/cloudrobo-sdk-client"
TARGET_URL = re.compile(
    r"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)"
    + re.escape(TARGET) + r"(?:\.git)?/?",
    re.I,
)
JSON_BLOCK = re.compile(r"^\x60{3}json[ \t]*\r?\n(.*?)^\x60{3}[ \t]*$", re.M | re.S)
REVIEW_FIELDS = (
    "reviewer", "reviewed_on", "decision", "delivery_id", "repository",
    "target_branch", "candidate_commit", "video_evidence",
    "validation_evidence", "approved_scope",
)


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, timeout=120,
    )


def approval_data(path):
    content = path.read_text(encoding="utf-8-sig")
    if not content.lstrip().startswith("{"):
        blocks = JSON_BLOCK.findall(content)
        if len(blocks) != 1:
            raise ValueError("审核表需要一个 JSON 区块，或提供独立 JSON 文件")
        content = blocks[0]
    record = json.loads(content, object_pairs_hook=unique_fields)
    if not isinstance(record, dict):
        raise ValueError("审核记录应为 JSON 对象")
    missing = [
        key for key in REVIEW_FIELDS
        if not isinstance(record.get(key), str) or not record[key].strip()
    ]
    if missing:
        raise ValueError("审核表缺少字段：" + "、".join(missing))
    return record


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("审核表包含重复字段")
    return fields


def commit_at(repo, ref, explanation):
    result = git(repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}")
    if result.returncode:
        raise ValueError(explanation)
    return result.stdout.decode("ascii").strip()


def check_delivery_hash(record, path):
    expected = record.get("delivery_sha256", "")
    if expected == "":
        return
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
        raise ValueError("审核表中的交付 SHA-256 格式无效")
    if path is None:
        raise ValueError("审核表登记了原包哈希，请用 --delivery-zip 提供原包")
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(65536), b""):
            digest.update(block)
    if digest.hexdigest() != expected.lower():
        raise ValueError("当前交付包与审核表登记的哈希不一致")


def run_checks(args, report):
    record = approval_data(args.approval)
    if record["decision"].strip() != "通过":
        raise ValueError("技术审核尚未通过")
    try:
        date.fromisoformat(record["reviewed_on"].strip())
    except ValueError:
        raise ValueError("审核日期应为有效的 YYYY-MM-DD") from None
    for key, expected in (
        ("repository", TARGET), ("target_branch", args.target_branch), ("delivery_id", args.delivery_id),
    ):
        if record[key].strip() != expected:
            raise ValueError(f"审核表的 {key} 与本次提交不一致")

    target_ref = f"refs/remotes/{args.upstream}/{args.target_branch}"
    if git(args.repo, "check-ref-format", target_ref).returncode:
        raise ValueError("目标分支或上游名称无效")
    if git(args.repo, "check-ref-format", f"refs/heads/{args.target_branch}").returncode:
        raise ValueError("目标分支名称无效")
    remote = git(args.repo, "remote", "get-url", "--all", "--", args.upstream)
    urls = remote.stdout.decode("utf-8", errors="replace").splitlines()
    if remote.returncode or len(urls) != 1 or not TARGET_URL.fullmatch(urls[0]):
        raise ValueError("上游 URL 应指向已确认的 CloudRobo Client 公开仓库")

    candidate = commit_at(args.repo, args.candidate, "无法在本地解析候选 commit")
    report["candidate_commit"] = candidate
    if record["candidate_commit"].strip().lower() != candidate:
        raise ValueError("待提交代码与审核表绑定的完整候选 commit 不一致")
    check_delivery_hash(record, args.delivery_zip)
    report["approval_binding"] = "通过"

    target = commit_at(args.repo, target_ref, "找不到目标远端跟踪引用，请先同步目标分支")
    report["target_commit"] = target
    merge = git(args.repo, "merge-tree", "--write-tree", "--name-only", "--no-messages", "-z", target, candidate)
    parts = merge.stdout.rstrip(b"\0\n").split(b"\0")
    tree = parts[0].decode("ascii", errors="replace")
    if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", tree):
        raise ValueError("无法计算合并结果，请检查共同基线和 Git 的 merge-tree 支持")
    if merge.returncode == 1 and len(parts) > 1:
        report["mergeability"] = "冲突"
        report["conflict_paths"] = [path.decode("utf-8", errors="replace") for path in parts[1:]]
        raise ValueError("候选与目标分支冲突，请由提交人员解决")
    if merge.returncode != 0:
        raise ValueError("Git 合并预检失败")
    report["mergeability"] = "可合并"
    report["merged_tree"] = tree
    if tree == git(args.repo, "rev-parse", target + "^{tree}").stdout.decode("ascii").strip():
        raise ValueError("合并结果与目标分支相同，请先核对已有 PR 或合入记录")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--upstream", required=True)
    parser.add_argument("--target-branch", required=True)
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--approval", type=Path, required=True)
    parser.add_argument("--delivery-id", required=True)
    parser.add_argument("--delivery-zip", type=Path)
    args = parser.parse_args()
    report = {
        "repository": TARGET,
        "target_branch": args.target_branch,
        "approval_binding": "未确认",
        "mergeability": "未检查",
    }
    try:
        run_checks(args, report)
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        report["preflight"] = "需处理"
        report["reason"] = str(error)
        print(json.dumps(report, ensure_ascii=True, indent=2))
        return 1
    report["preflight"] = "通过"
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
