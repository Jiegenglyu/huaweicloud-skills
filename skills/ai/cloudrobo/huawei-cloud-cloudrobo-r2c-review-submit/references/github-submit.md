# GitHub 提交与状态核对

## 确认已审提交

目标项目是公开仓库 `huaweicloud/cloudrobo-sdk-client`，R2C 代码位于 `packages/cloudrobo-r2c/`。先读实际目标分支的 `CONTRIBUTING.md`、CI 和维护者约定，确认目标分支、推送远端及来源分支。Fork 来源与上游目标分别确认。

收齐目标仓库候选 commit、人工审核表、交付标识和提交人授权。准备审核表时可用 `git rev-parse` 读取候选的完整哈希。用 `git remote get-url` 核对上游，获取目标分支最新远端提交并更新本地远端跟踪引用，然后运行本地预检。

```bash
python3 scripts/check_submission.py --repo '/path/to/checkout' --upstream upstream --target-branch main --candidate 'refs/heads/feature_example' --approval '/path/to/reviewed-approval.md' --delivery-id 'delivery-id'
```

已在审核表登记原始 ZIP 哈希时，加 `--delivery-zip '/path/to/delivery.zip'`。脚本使用本地远端跟踪引用。它核对审核记录与所指代码是否一致，并用 Git 生成本地合并结果，保持工作树和分支引用原样。脚本的通过结果仅覆盖版本绑定和合并预检。

按目标分支规定完成本地检查。核对最终差异的路径、安装注册、默认空运行、必要的定向测试和仓库门禁。需要在合并结果上验证时，使用隔离工作区及同一候选和基线。记录命令、结果和对应 commit。目标前进时重检基线，候选变化时重新绑定审核。

多型号候选按厂商目录查找硬件代码。逐项用配置、`hardware.type`、工厂及型号选择参数核对加载入口，再确认人工审核表覆盖 PR 声明的每个型号和接入方式。共用工厂和联调样例时也须核对各条验证记录的覆盖范围。

## 写入远端前后

1. 核对 GitHub 身份及来源分支完整名称，确认授权覆盖当前操作。用 `git remote get-url --push --all` 验证写入远端只有一个确认过的 URL，指向上游的专题分支所在仓库或获准的 Fork。来源引用只使用获准的专题分支。同仓提交时，来源和目标必须是不同分支。通过已核对的 push URL 读取来源分支，通过上游 URL 读取目标分支。上游前进时先更新本地基线并重检。存在同名远端分支时，远端头与预期一致才继续。若要更新已知旧提交，确认已获授权且为快进。差异不明时交提交者处理。
2. 查已有开放 PR。用 `gh pr list --repo github.com/huaweicloud/cloudrobo-sdk-client --state open --base "$target_branch" --head "$source_branch" --json number,url,headRefOid,headRefName,headRepository,headRepositoryOwner,baseRefName`，再核对来源仓库所有者及仓库名。需要全量核对时使用 GitHub API 的明确 head/base 条件并分页。
3. 将已审候选 SHA 推送到已确认的来源分支，以 `git -c push.followTags=false push "$source_remote" "$candidate_sha:refs/heads/$source_branch"` 为例。使用常规推送。推送后从远端校验来源分支的 SHA。
4. 已有匹配 PR 时复用。用户要求更新正文时保留现有手写内容。没有匹配项时用 `gh pr create` 的 `--repo github.com/huaweicloud/cloudrobo-sdk-client`、`--base`、`--head`、`--title` 和 `--body-file` 创建。个人 Fork 使用 `所有者:分支` 作为 `--head`。CLI 无法选择已确认的来源仓库时使用 GitHub 的结构化 PR 操作。本地草稿直接保存在工作区。
5. 推送成功但创建结果不明时，按相同仓库和分支组合查询后再重试。创建或复用后，可用 `gh pr view` 的 `headRefOid`、`baseRefName`、`statusCheckRollup` 和 `reviewDecision` 核对并返回 PR 链接与状态。检查未开始或仍在排队时如实报告。维护者完成 Squash Merge。

公开 PR 正文只引用明确允许公开的内容。审核表、受控视频及日志保存在相应审核渠道。

## PR 正文模板

```markdown
## 型号与支持范围

- 厂商、型号及需求编号
- 已验证能力和适用范围，按型号及接入方式列出
- 目标分支、已验证的基线和候选 commit

## 代码与复现

- 配置、云侧样例、硬件适配器和注册入口
- 多型号共用入口时写明各自的选择方式
- 默认空运行、依赖及复现说明
- 本地检查、结果和已知限制

## 审核与证据

- 可公开引用的审核结论及候选 commit
- 可公开的验证摘要和证据链接，标注各自对应的型号及接入方式
- 目标仓库上的验证或复验结果
```
