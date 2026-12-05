# 厂商评审 PDF 模板（JSON 内容 / 固定版式）

验收依据取自用户指定本地 SDK 0.2.8 或同哈希包内 `r2c_sdk_python/skills/r2c/`（未提供则报待提供，不降级）。PDF 中写明 SDK 0.2.8 及包内文件和章节；公开产品文档可用于平台操作。省略不完整的 GitHub 适配 skill 链接。

面向厂商的补件指南默认输出 PDF。本模板把版式固定下来：**agent 只填写普通 JSON，不写 Python、HTML 或 ReportLab**。字体、字号、颜色、页边距、分页、标记转义、链接和图片/表格/框图排版全部由 `scripts/build_review_pdf.py` 负责。

**厂商外发版内容边界**：PDF 只回答「还需要做什么才能提交」，只列待补文件、待补联调证据、现场待确认与提交前置顺序，每项给具体步骤、完成标志和基准对应；不列已交付文件清单、已交付测试或通过项，也不使用「已交付」双栏或「已提供」图例。逐项证据、已交付项与结论保留在内部评审记录。架构图只画补齐后目标链路并标清未来状态（待补入口、补齐后联调验证）。

**有缺口或待确认时，安全动作联调写成一条工作流（按型号）**：首页只列一次（现场确认至少三个等效安全位置/安全动作及适用条件 → 补全 cloud adapter 样例并写入同一组动作、执行验证 → 视频记录真实机器人与平台对应验证过程），细节放附录；样例与视频/日志按编号互相引用同一组三个动作；不得声称已有动作已验证通过或捏造安全值，现场执行与安全由负责人决定；日志如非基准必交标为建议保存；区分 SDK 原要求（样例内至少三个经验证安全位置）与本项目视频要求。位置控制型号写安全位姿与关节回读。等效审核结论限定：SDK 只规定「安全位置」，未说明速度/摇杆四足、只读等无位置语义型号如何等效满足；现场确认与已有动作记录仅为证据，不得据此擅自判「满足」；能否等效满足待基准负责人解释，未解释前标待确认；确无样例或安全位置标缺失。不得降低或豁免 SDK 要求；只读声明不能免除样例与安全位置要求。SDK 未强制日志/观测编号记录，日志为建议保存、非 SDK 必交，不创造 SDK 没有的强制记录。本项目视频要求仍适用：只读核对观测上报。

- 版式基准：固定版式由本包 `scripts/build_review_pdf.py` 实现（18mm 页边距、A4、宋体 10/17.5、卡片、图例配色）；历史基准成品仅作内部对照，不作为运行依赖。
- 样式来源：本包 `scripts/build_review_pdf.py`（不依赖工作区或厂商目录路径）。
- 渲染入口：`scripts/build_review_pdf.py`
- 示范数据：`templates/example_review.json`（虚构的 A1 / A2 示例，仅供理解结构与版式）
- 校验入口：`scripts/verify_review_pdf.py`
- 正常页数：3–4 页；默认上限 4 页

不要修改渲染器来适配单个厂商，也不要复制出第二份渲染器。换厂商只换 JSON 内容。

## 可复跑命令

可在任意工作目录执行（`$SKILL` 按实际路径替换）：

```bash
# 任意 cwd 均可；SKILL 指向本包绝对路径；PY 为同一个已装依赖的解释器
SKILL="/绝对路径/huawei-cloud-cloudrobo-r2c-review-submit"
PY=python3   # 或 venv/bin/python（已装 reportlab+Pillow+PyMuPDF）

# 0. 依赖检查（缺则安装或换解释器）
"$PY" -c "import reportlab, PIL, fitz; print('deps ok')"

# 1. 校验 JSON 并试排版（不写文件）
"$PY" "$SKILL/scripts/build_review_pdf.py" --submission --data "$SKILL/templates/example_review.json" --check

# 2. 生成 PDF
"$PY" "$SKILL/scripts/build_review_pdf.py" --submission --data review.json --out review.pdf

# 3. 同一解释器校验 PDF 并输出四页低分辨率拼图
"$PY" "$SKILL/scripts/verify_review_pdf.py" --pdf review.pdf \
  --data review.json --report review.verify.json --contact-sheet contact_sheet.png
```

- 生成与校验优先共用已装依赖的解释器（Python 3.10+ + reportlab + Pillow + PyMuPDF）。环境已装则直接用；缺则 `pip install reportlab pillow pymupdf`，也可分别使用已装 reportlab 与 Pillow 的解释器构建，以及已装 PyMuPDF 的解释器校验。
- 不硬编码任何本机绝对路径或固定解释器；可在任意 cwd 调用（脚本与数据用绝对路径或相对 cwd 路径均可）。
- 校验脚本只读 PDF，不修改文件；拼图是低分辨率 PNG，可自动校验后做视觉抽查，也可查看页面渲染图；目检不替代自动校验，不得据目检改写事实，结论一并交审核人。

## 依赖检查、配置、跨平台与错误处理

- **依赖检查**：运行前 `python3 -c "import reportlab, PIL, fitz"`；任一缺失即安装（`pip install reportlab pillow pymupdf`）或改用已装解释器/venv。构建只需 reportlab+Pillow，校验只需 PyMuPDF；推荐同一解释器装齐三者以保证构建/校验一致。
- **配置（环境变量）**：`R2C_PYLIBS`（含 reportlab/Pillow 的目录，仅补 sys.path）；`R2C_REVIEW_FONT`（显式 CJK TTC/TTF，写错报错不静默回退）；`R2C_VERIFY_PYTHON`（已装 PyMuPDF 的解释器，供调用方选择）。均非必需。
- **中文字体**：优先 `R2C_REVIEW_FONT`；否则按平台候选自动定位简体 Regular+Bold（macOS Songti.ttc；Linux NotoSansCJK/wqy-microhei；Windows simsun/msyh）。TTC 自动选简体 Regular/Bold 面；缺 Bold 或缺字形报错。均无候选则报「字体待提供」并停止，不降级版式、不用 Helvetica 替代中文。
- **跨平台前提**：Python 3.10+；类 Unix 与 Windows 均可（路径用 pathlib/环境变量）；字体候选覆盖三平台但 Linux/Windows 具体字体面需本机确认；CJK 字形覆盖以所选字体为准。
- **错误处理**：缺依赖/缺字体/缺字形/超页/超宽/非法链接/无效 JSON 均打印中文可操作说明并以退出码 2 停止，不写 PDF、不静默裁切、不缩字号；校验失败退出码 1 并给出逐条 check 报告。

## JSON 结构

新建外发报告使用 v2：

```json
{
  "schema": "r2c-review-pdf/v2",
  "meta": {
    "document_title": "PDF 元数据标题",
    "footer": "厂商/型号 · 文档名称 · 日期",
    "author": "R2C 评审",
    "subject": "R2C 厂商材料审核与补充指导",
    "max_pages": 4
  },
  "findings": [
    {"id": "R01-01", "anchor": "sample", "cover": true},
    {"id": "R08-01", "anchor": "startup-config", "cover": false}
  ],
  "pages": [
    {"id": "conclusion", "blocks": []},
    {"id": "structure", "blocks": []},
    {"id": "appendix", "blocks": []}
  ]
}
```

`findings` 是内部索引，不印进 PDF。从本次内部记录抄入每条需要厂商处理或确认的发现编号。用 `anchor` 指向后页对应正文，首页标红时设 `cover: true`。同一正文可处理同等首页状态的多条发现，逐条写清触发条件和处理方法。

- **合并补法**填写 `first_step`，值为首步标题的 anchor。发现的 `anchor` 指向首步或紧邻首步前的流程总标题。脚本按标题顺序检查，避免跳到后续步骤。
- **首页问题简述**用 `summary: true`。首页标题下方段落用 `[[一句话说清具体问题|#正文标题anchor]]`，脚本检查该链接确实在首段。正文给完整影响和补法。摘要状态与是否标红分别根据证据判断。

审核人用内部记录回查报告事实、问题是否选对及落点顺序。旧 v1、v2 输入可复渲染，新报告按上述规则填写 v2。

### meta

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `document_title` | 是 | PDF 属性中的标题，不出现在正文 |
| `footer` | 是 | 每页左下角页脚；建议「厂商 型号 · 文档名 · 日期」，不得超过版心宽度 |
| `max_pages` | 是 | 3–4；正常 3–4 页 |
| `author` / `subject` | 否 | PDF 元数据，不参与排版 |

### pages

- `pages` 是 3–4 个逻辑页；每页 `id` 唯一，`blocks` 非空。
- 每页内容按真实排版高度检查。放不下就报错，不会自动裁切或缩小字号。
- 页数不足 3 或超过 4 直接报错。需要「安全续页」时，在不超过 4 页的前提下把末尾区块移到新增页；已经 4 页则只能压缩内容。

### blocks

| `type` | 字段 | 用途 |
| --- | --- | --- |
| `heading` | `level`(1–3)、`text`、`anchor`(选) | 标题；`anchor` 供页内跳转 |
| `paragraph` | `text`、`muted`(选) | 正文；`muted:true` 用页脚字号的小字 |
| `item` | `n`(选)、`text` | 编号条目，悬挂缩进；`n` 为 1–99 |
| `cards` | `items`(2)、`columns`(只支持 2) | 可选双栏卡片；每项 `title` + `text`。外发版不用于已交付项并列，通常不用 |
| `tree` | `rows`（每行 `line` + `note`） | 目录树；渲染器算列宽，不缩小字号 |
| `table` | `rows`、`widths`(选)、`mono`(选) | 表格；`widths` 用数字或 `null` 分配余量 |
| `diagram` | `layers`、`edges`、`legend` | 分层接入图；每层 1–2 个节点 |
| `fill` | `lines`（1–6 行） | 浅底填写示例框 |
| `spacer` | `height`（1–40） | 细分隔间距 |

`cards` 是可选双栏区块：两栏等宽、同顶、同标题基线，中间竖线，文字不跨线。外发版不使用「已交付」双栏；确需两栏且不含已交付项时可用，不要用 `table` 手工模拟。输入无 `cards` 时校验器把该检查记为 N/A；有 `cards` 时仍逐项检查。

`diagram` 节点字段：

```json
{"id": "local", "title": "本机键盘与测试程序",
 "lines": ["已有本机测试及现场记录"],
 "tone": "provided", "size": "half", "align": "center"}
```

- `tone`：`provided`（蓝）、`delivered`（绿）、`pending`（橙）、`missing`（灰虚线）。厂商外发版只用 `pending`（补齐后联调验证）与 `missing`（待补入口），不用 `provided`/`delivered`，图例同步；内部记录可区分已提供/待补/待验证。
- `size`：`wide`（380pt）、`half`（190pt）、`compact`（140pt）。
- `align`：单节点层的 `start`/`center`/`end`。
- `edges`：`from`、`to`、`label`(选)、`direction`=`down|up|both`、`style`=`solid|dashed`。反向边会并排偏移；标签自动避让节点框。
- `legend`：最多 6 项，`tone` + `text`。

## 受限行内标记

JSON 文本默认全部转义；只有以下标记生效。要显示字面量 `**`、`` ` ``、`[[`，前面加反斜杠。

| 写法 | 结果 |
| --- | --- |
| `**粗体**` | 宋体 Bold，不使用 Helvetica 粗体 |
| `` `代码/路径` `` | 深色宋体、不可在中间断行；两侧加极窄断行点 |
| `[[显示文字 →\|#anchor]]` | 页内跳转；`#anchor` 必须由某个 heading 的 `anchor` 定义 |
| `[[显示文字 →\|https://...]]` | 外部链接；只允许 http(s)，不联网校验可达性 |
| `\*` | 字面星号 |

链接目标在生成前解析：内部锚点不存在、URL 为 `javascript:`/`file:`/相对路径、标记未闭合，都会报错，不写 PDF。外部链接只校验语法，不做网络请求。

## 字体依赖与报错

- 默认 `/System/Library/Fonts/Supplemental/Songti.ttc`：自动选 `STSongti-SC-Regular` 与 `STSongti-SC-Bold`（简中，拒绝 Light/Black/TC）。
- ReportLab 以子集方式嵌入 TTF；所有中文只用宋体 Regular/Bold，不会落回 Helvetica。
- 自定义字体：`R2C_REVIEW_FONT=/绝对路径/字体.ttc`。显式设置后**严格使用**该文件，路径写错不会静默回退。
- 缺字体、字体无 Bold、文本含字体没有的字形（例如 emoji）都会报错，并说明处理方式；不会显示方框或 `?`。

## 分页与溢出

渲染器用 `Flowable.wrap()` 的实际高度逐块累计，再与版心可用高度比较：

- 超出时退出码 2，错误信息给出页码、超出 pt、约几行、哪个区块，并明确「未写出 PDF」。
- 不静默裁切、不自动缩字号、不把表格/图/卡片切一半。
- 处理方式只有两种：压缩该页文字，或在总页数 ≤4 的前提下把末尾区块移到新增页。
- 生成后再核对实际页数；若 ReportLab 实际页数与 JSON 不一致，同样报错并停止写出。

## 校验内容

`verify_review_pdf.py` 检查并通过时打印 `PASS`、退出码 0；失败打印 `FAIL`、退出码 1：

- 页数、A4、无空白页；
- 所有正文字体为嵌入的宋体 Regular/Bold，无 Helvetica 回退、无 Light/Black；
- 文字与图形都在版心内，页脚在页脚带；
- 同页文字不重叠，文字不跨越卡片分隔线；
- 双栏卡片标题同一基线、左右分栏（输入无 `cards` 时该检查记为 N/A，存在时照常检查）；
- 外发版不做已交付清单式表述（自动初筛，文件级语义由审阅人核对）；不暴露本机工作区路径；
- 代码/路径不在中间折断；目录树每行完整；
- 架构图节点文字在各自框内，边标签齐全；
- 内部链接落到标题、外部链接为 http(s)、数量与 JSON 一致；
- 页脚与页码齐全；
- 输出 `contact_sheet.png`（2×2，低分辨率）。

报告 JSON 含每条检查的 `ok`/`detail`，便于 agent 只改失败项。

## 错误路径（已用 fixture 验证）

| 输入 | 预期 |
| --- | --- |
| 某页追加大量正文 | `第 N 页内容超出可用高度 X pt…未写出 PDF` |
| `#missing-anchor` | `内部链接目标不存在` |
| `javascript:alert(1)` | `链接地址不合法…禁止 javascript:` |
| 未知 `type` 或未知字段 | `type='html' 不支持` / `含未知字段` |
| emoji 等缺字形 | `含当前字体没有的字形` |
| 5 页 | `pages 有 5 页，超过 meta.max_pages=4` |
| `R2C_REVIEW_FONT` 指向不存在文件 | `缺少中文字体，未生成 PDF` |

## 换厂商的最小步骤

厂商提交前补齐指南先跑 `build_review_pdf.py --submission --data review.json --check`，生成时保留 `--submission`。它检查首页、红字标记和每项缺口的独立跳转。审核人仍需核对链接语义、材料是否真缺、术语和条件是否准确。目录中的视频、位置确认和审核表可按凭证名称列示，除非基准明确指定，否则不要把示意文件名写成必交格式。

首页区块顺序为标题、简短结论和问题摘要（与图例共用一个段落）、阶段标题（heading）和目录树（tree）。两阶段都适用时，先放「厂商送审包」，再放「GitHub PR 候选」。仅审核单一阶段时可只放该阶段。页尾可加纯导航链接。首页摘要只点出本次最需要厂商留意的实际问题，没有则省略。

按客户会问的问题起标题，例如「接下来怎么补」「联调视频要拍到什么」「启动配置哪里要改」。用动词和短句写步骤，例如把「记录的可追溯性」写成「用时间或观测编号把画面和日志对起来」。首页目录不重复流程正文。后面的详细步骤仍要写清做什么、怎么做、做完怎么检查；遇到只读或实机执行等条件，直接说明什么时候才需要做。示例标题和动作随本次交付调整。

外发版按客户的阅读顺序写。有明确合入目标时，首页直接展示目标目录和缺项；其他场景首页先用一句话给出结论。详细步骤先交代要交什么，再说明操作和完成标准。标题、步骤、填写框和表格直接写动作，不列责任人或团队分工。只有安全确认、授权或审核签署是验收条件时，写明所需确认或凭证。用短句，一段只说一件事。保留 SDK 标准术语、参数和文件名，首次出现时紧跟一句通俗解释。把技术细节、例外条件和原文定位放在对应步骤之后。发出前逐项检查，首次接触项目的读者能否据此知道下一步做什么、做完如何自查，并核对简化措辞是否保留强制要求和适用条件。

首页用与厂商指南一致的目标布局。只读本地空运行和仅上报的云端录像各写清验收现象。候选版本与独立审核表在 GitHub PR 候选下注明「提 PR 前」。只有本阶段已核实的阻塞缺项设置 `"status": "missing"`，并在 `note` 写「缺」及补法链接。单步可跳到具体补法；合并补法必须从首步开始。按已核实情况写代码落点、受控证据和阶段要求，路径待确认时按职责示意。

1. 先完成本次证据矩阵。参考 `templates/example_review.json` 的结构新建工作副本，清除所有示例事实和不适用区块。
2. 按本次证据填写 `meta`、`findings` 和各页 `blocks`。从内部评审表逐条核对正文，涵盖已交文件中需要改的问题和待确认事项。核对触发条件、实际影响和复核方法；清掉其他厂商的示例事实，保留 3–4 页结构。
3. 先 `--check`，再生成 PDF。
4. 跑校验和拼图；把拼图和报告路径交给 Codex/审核人目检。
5. 不修改 `build_review_pdf.py`；若模板能力不足，先改模板并补 fixture，再用于厂商。
