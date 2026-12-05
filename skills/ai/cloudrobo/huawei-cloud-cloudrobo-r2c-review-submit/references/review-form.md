# 人工技术审核表

由有权审核的人填，或由操作者从可信审核渠道提供。收齐交付材料、现场证据及待提交候选后，按 R01–R10 复核适用项再填写结论。Skill 在提交前另行检查目标基线和候选。

保留下面的 JSON 区块并填写值，也可保存为独立 JSON 文件。日期使用 `YYYY-MM-DD`，候选 commit 使用 Git 完整哈希。在 video_evidence 填写真实云端联调视频的文件或受控链接、片段时间和已核能力；日志填写审核人员可访问的入口。结论填 `通过`、`需修改` 或 `待审核`。

```json
{
  "reviewer": "",
  "reviewed_on": "",
  "decision": "待审核",
  "delivery_id": "",
  "delivery_sha256": "",
  "repository": "huaweicloud/cloudrobo-sdk-client",
  "target_branch": "",
  "candidate_commit": "",
  "video_evidence": "",
  "validation_evidence": "",
  "approved_scope": ""
}
```

`delivery_sha256` 是可选的原始 ZIP 哈希。填写后提交时核对同一 ZIP。目录交付可用明确的交付标识和候选 commit。

表后附审核记录或其受控链接，写明现场和技术审核结论、发现与修复情况。另行标注可公开的摘要和证据。审核人身份与表格来源由操作者核实。结构化字段通过只说明记录与提交对象相符。

一个候选 commit 涉及多型号或多接入方式时，可以使用一张审核表。在 `approved_scope` 写清已审范围，审核记录逐项关联型号、接入方式、验证结果和视频片段。共用证据时注明它实际覆盖的范围。

已经使用团队的人工评审表时，可以继续使用原表。由操作者确认其来源，Skill 逐项摘录已经填写的结论、提交号和证据，生成供脚本读取的临时 JSON，并在内部报告保留原表的引用。缺少或无法确定的字段请审核人补齐。人工结论和候选 commit 以原记录为准。
