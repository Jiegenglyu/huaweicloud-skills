# 机器人适配与材料提交指南

第一次接入的厂商可以从安装工具开始，按本文完成适配、验证和送审。适配的作用是让接入平台能读取机器人的状态，并让机器人正确理解平台发来的动作。完成后，交付机器人配置、联调样例、适配代码、验证记录和云端联调视频。

技术要求以接入方配发的 SDK 0.2.8 包内适配 Skill 为准。先读 `skills/r2c/SKILL.md` 选接入方式，再按 `skills/r2c/references/r2c-custom-robot.md` 第 7、8 节检查空运行和云侧动作样例。本文的 V 编号对应随包检查表的 R 编号。补件后，用同一型号和更新后的交付标识把新证据指回对应检查项。

## SDK、适配与仓库入口

| 你要做什么 | 链接打开的内容 | 接下来怎么做 |
| --- | --- | --- |
| 获取官方 R2C SDK | [官方 R2C SDK 下载与安装说明](https://support.huaweicloud.com/sdkreference-cloudrobo/cloudrobo_03_0002.html#cloudrobo_03_0002__section1328823919411) | 使用接入方配发的 SDK 软件包，或按说明用有权限的账号登录 CloudRobo 控制台，在 **运行管理 → 机器人**页面下载。 |
| 安装适配 Skill 并做本地联调 | [官方适配 Skill 安装与本地联调](https://support.huaweicloud.com/usermanual-cloudrobo/cloudrobo_02_0045.html#cloudrobo_02_0045__section1385017186206) | 解压 SDK 后，将 `skills/r2c/` 安装到编程助手。使用控制台软件包调测时，对照该章节的观测和动作验证步骤。 |
| 查看适配交付要求 | [官方 R2C 适配源码技术规范](https://support.huaweicloud.com/usermanual-cloudrobo/cloudrobo_02_0045.html#cloudrobo_02_0045__section16971739202211) | 核对机器人配置、联调样例和机器人适配器三类交付代码。编写时阅读软件包内的 `skills/r2c/references/r2c-custom-robot.md`。 |
| 找到 R2C 公开源码 | [仓库中的 R2C 源码目录](https://github.com/huaweicloud/cloudrobo-sdk-client/tree/main/packages/cloudrobo-r2c) | 打开 `packages/cloudrobo-r2c/`，按下表查找接口和示例。 |
| 确认目标项目和贡献流程 | [CloudRobo Client 公开仓库](https://github.com/huaweicloud/cloudrobo-sdk-client) · [公开仓库贡献指南](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/CONTRIBUTING.md) | 仓库主页用于确认项目，贡献指南说明开发、测试和评审流程。实际提交入口、目标分支和权限由维护者确认。 |

### 三类适配文件及代码参考

1. **机器人配置文件** `robot_<型号标识>_config.yaml`。指定要加载的硬件 Adapter、连接参数、观测和动作映射，默认开启空运行。
2. **云侧联调样例** `<型号标识>_cloud_adapter.py`。在本地模拟云侧，接收机器人观测并发布现场确认过的测试动作。
3. **硬件 Adapter 实现** `<型号标识>_hardware_adapter.py` 或 `<型号标识>_adapter.py`。对接厂商 SDK，负责连接真机、读取观测、处理动作和释放资源。

先准备一份**厂商自己的最小样例**，它提供待接入设备实际的连接、观测、动作和退出方式。使用控制台 SDK 做适配时，先读 SDK 内的 `skills/r2c/references/r2c-custom-robot.md`。其中的自定义 Adapter 示例导入 `r2c_sdk.core.interfaces.IRobotHardwareAdapter`，对应同包源码 `src/r2c_sdk/core/interfaces.py`。 [官方适配 Skill 安装与本地联调](https://support.huaweicloud.com/usermanual-cloudrobo/cloudrobo_02_0045.html#cloudrobo_02_0045__section1385017186206)

准备 GitHub 仓库候选代码时，使用下表核对目标包的接口、配置、联调样例和注册。仓库模拟示例用来参考代码结构，设备参数与测试动作使用待接入型号的厂商资料和现场确认值。

| 想知道什么 | GitHub 仓库参考 | 重点看什么 |
| --- | --- | --- |
| 核对 PR 候选的硬件 Adapter 接口 | [GitHub 仓库的硬件适配接口 interfaces.py](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/packages/cloudrobo-r2c/src/cloudrobo_r2c/core/interfaces.py) | 候选代码使用仓库的 `cloudrobo_r2c.core.interfaces.IRobotHardwareAdapter`。四个基础方法与随包指南的示例对应。 |
| 组织硬件 Adapter 实现和工厂 | [模拟机器人适配器 dummy_robot.py](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/packages/cloudrobo-r2c/src/cloudrobo_r2c/robots/dummy_robot.py) | 看适配器类和创建适配器的函数。用厂商最小样例接入实际设备。 |
| 配置文件怎么写 | [模拟机器人配置 robot_dummy_config.yaml](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/packages/cloudrobo-r2c/src/cloudrobo_r2c/config/robot_dummy_config.yaml) | 参考硬件选择、运行设置和数据映射的结构。示例的空运行开关默认关闭，厂商交付的默认配置须开启空运行。 |
| 怎样接收观测并发布测试动作 | [模拟云侧联调示例 dummy_cloud_adapter.py](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/packages/cloudrobo-r2c/examples/dummy_cloud_adapter.py) | 看样例如何订阅观测和发布动作。自家型号的测试动作使用现场确认过的值。 |
| 怎样只读查看观测 | [观测订阅示例 observation_subscriber.py](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/packages/cloudrobo-r2c/examples/observation_subscriber.py) | 看样例如何订阅并查看机器人观测。 |
| 怎样注册新型号的适配器 | [R2C 包配置与适配器注册 pyproject.toml](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/packages/cloudrobo-r2c/pyproject.toml) | 在适配器注册表中查看已有型号如何关联到创建适配器的函数。 |

只阅读示例时，打开上表链接即可。需要把源码交给编程助手时，可以在公开仓库主页选择 **Code → Download ZIP**。准备提交的工作副本使用维护者确认的入口和目标分支。贡献指南中的分支示例供参考。 [CloudRobo Client 公开仓库](https://github.com/huaweicloud/cloudrobo-sdk-client) · [公开仓库贡献指南](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/CONTRIBUTING.md)

## 第一步 备齐工具和资料

1. 解压接入方配发的 **R2C SDK 软件包**。有下载权限的账号可按官方说明登录控制台，在机器人管理页面下载 SDK 软件包。如果看不到机器人管理菜单、下载按钮或解压后的 `skills/r2c/`，请接入方提供本次接入使用的软件包。 [官方 R2C SDK 下载与安装说明](https://support.huaweicloud.com/sdkreference-cloudrobo/cloudrobo_03_0002.html#cloudrobo_03_0002__section1328823919411)
2. 准备一台能连接待接入机器人的电脑，安装能读取项目文件并使用 Skill 的编程助手。按对应开发包的安装说明准备运行环境，再按厂商资料装好机器人所需的驱动和开发组件。控制台软件包与 GitHub 仓库的目录和启动方式各有对应说明，运行时按实际使用的代码来源选择。
3. 在编程助手里打开本次要修改的项目目录，准备厂商手册、运行样例和脱敏后的测试记录。设备的连接凭据留在本地受控位置。

**完成标志**是开发包的安装检查通过，编程助手能看到项目文件，并且电脑能按厂商说明连接机器人。

## 第二步 安装并确认适配 Skill

Skill 是编程助手按步骤完成某类任务的指引。这里使用 **R2C SDK 随包提供的适配 Skill** 来生成和检查适配文件。

1. 找到软件包解压后的 `r2c_sdk_python/skills/r2c/`，或打开接入方配发的完整 `r2c/` 目录。这一级应能看到 `SKILL.md` 和 `references/`。
2. 把整个 `r2c/` 目录复制到编程助手的技能目录。以码道为例，复制后的文件应位于项目根目录下的 `.codeartsdoer/skills/r2c/SKILL.md`。使用其他助手时，按该助手的说明选择项目级或个人级技能目录，并保留 `references/`。 [官方适配 Skill 安装与本地联调](https://support.huaweicloud.com/usermanual-cloudrobo/cloudrobo_02_0045.html#cloudrobo_02_0045__section1385017186206)
3. 重新打开项目或新建会话，按助手的用法选择适配 Skill。支持斜杠命令的助手可尝试输入 `/r2c`，再问它「请读适配指导，告诉我开始前需要哪些资料」。若助手找不到 Skill，检查当前打开的项目、安装位置和文件夹层级，再重新加载。

**完成标志**是助手能读到适配指导，并指出本次需要的厂商资料、最小样例和现场验证输入。

## 第三步 跑通机器人最小样例

最小样例是一个可以单独运行的小程序，用来确认机器人原有的连接、读状态、执行受控动作和退出流程。后续适配以这段在现场跑过的样例为依据。

1. 优先使用厂商手册附带的样例。没有现成样例时，把开发手册、设备连接说明和安装方式交给编程助手，请它先写一份**连接、读取状态、正常退出**的最小样例。用实际机器人跑一遍，保存一份可分享的状态输出。状态或图像等机器人上报的数据在后文统称为「观测」。
2. 请现场人员按厂商流程示教或读取至少三个安全位置，记录每个位置的名称、实测值、单位和参考位置，并确认从当前状态到各目标的路径和停止条件。由具备权限的现场人员依据厂商手册验证受控动作，再把样例和已确认的位置一起提供给编程助手。位置用现场记录填写。
3. 写下启动、检查输出和停止样例的步骤。若连接或读取失败，先按厂商手册排查设备连接、运行环境和依赖，再开始适配。

**完成标志**是样例能从实际设备读到观测，现场人员已确认受控动作与安全位置，退出后设备连接能正常释放。

## 第四步 让编程助手按指导生成适配

在打开的项目里调用适配 Skill，并提供厂商手册、最小样例、观测记录、安全位置记录和接入方给的适配指导。可以复制下面的话，将括号里的内容替换为实际文件或说明。

```text
请使用已安装的 R2C 适配 Skill，先阅读它的适配指导。
待接入型号是［待接入型号］。资料包括［厂商手册］、［已运行的最小样例］、
［真实观测记录］和［现场确认的安全位置记录］。
当前要修改的项目是［项目目录］。
使用控制台 SDK 时，对照随包指南和同包接口；使用 GitHub 源码时，对照［目标分支的 R2C 子目录］及其接口。

请按指导在当前项目中生成机器人配置、联调样例和机器人适配代码。
请基于最小样例实现实际的连接、读取、动作处理和退出，默认开启空运行。
同一厂商的多个型号在同一项目中维护时，将硬件 Adapter 放在 robots/ 下的同一厂商目录，逐型号记录对应入口。
资料不足时列出待补项，由我或现场人员确认后再继续。

请按「三类适配源码、配套文件、交付说明」列出生成和修改的文件及其相对路径。
列出需要填写的配置和待确认项，并给出可复制的安装、
加载检查、观测验证、动作空运行、平台连接和停止步骤，注明各步骤从哪个目录运行、
用哪个窗口、哪些占位内容需要替换、成功时能看到什么。
本轮只准备适配和验证步骤，现场人员负责启动和执行实机验证。
```

### 适配 Skill 新增或修改的三类代码

下面的文件名用 `<型号标识>` 代指同一个型号，例如用厂商和型号的小写英文、数字和下划线组成标识。路径相对于解压的控制台 SDK 根目录 `r2c_sdk_python/`。

| 代码 | SDK 指南示例路径 | 文件需要做什么 |
| --- | --- | --- |
| 机器人配置 | `config/robot_<型号标识>_config.yaml` | 选择并加载硬件 Adapter，描述连接参数和观测、动作映射。默认开启空运行。 |
| 云侧联调样例 | `examples/<型号标识>_cloud_adapter.py` | 在本地模拟云侧收发。为至少三个经现场验证的安全位置准备测试动作。每收到一条机器人观测，就按顺序发下一个动作，发完一组再从头开始。少于三个位置时报错，禁止用定时器循环发送。 |
| 硬件 Adapter | `src/r2c_sdk/robots/<型号标识>_hardware_adapter.py` | 接入真实设备，负责连接、读取观测、处理动作和释放资源，并支持适配器自身的空运行。自定义实现遵循 `IRobotHardwareAdapter`。 |

厂商 SDK 已能提供对应功能时，可按随包指南通过工厂函数复用现成适配器。设备连接或动作处理需要自定义时，实现自己的硬件 Adapter。入口也可命名为 `<型号标识>_adapter.py`。拆成目录时，可用 `src/r2c_sdk/robots/<型号标识>/<型号标识>_adapter.py`，并把 `__init__.py` 和实际导入的模块一并交付。核对配置所引用的类或工厂指向真实入口。 [官方适配 Skill 安装与本地联调](https://support.huaweicloud.com/usermanual-cloudrobo/cloudrobo_02_0045.html#cloudrobo_02_0045__section1385017186206) · [官方 R2C 适配源码技术规范](https://support.huaweicloud.com/usermanual-cloudrobo/cloudrobo_02_0045.html#cloudrobo_02_0045__section16971739202211)

**完成标志**是三类代码及其依赖可定位，配置能加载对应的硬件 Adapter，联调样例能找到已确认的安全位置，默认配置保持空运行。

## 第五步 按顺序调测

按实际使用的项目选择调测说明。一项通过后再进入下一项。每次保存实际运行步骤、所用配置和验证结果，录屏时同时留出设备现场画面。

- 使用控制台下载的 SDK 时，参考官方示例的观测订阅和动作发布步骤。 [官方适配 Skill 安装与本地联调](https://support.huaweicloud.com/usermanual-cloudrobo/cloudrobo_02_0045.html#cloudrobo_02_0045__section1385017186206)
- 使用 GitHub 源码时，从仓库包说明查安装和客户端启动，从使用示例查观测与动作的收发。 [仓库 R2C 包说明](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/packages/cloudrobo-r2c/README.md) · [仓库 R2C 使用示例](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/packages/cloudrobo-r2c/docs/examples.md)

| 顺序 | 怎么做 | 看到什么算通过 |
| --- | --- | --- |
| 加载检查 | 在项目使用的运行环境中按指导检查代码和配置。若找不到文件或组件，先核对运行目录及安装说明。 | 配置能读取，适配能加载，运行所需组件齐全。 |
| 真实观测 | 保持空运行。按指导先在一个窗口打开观测接收工具，再在另一个窗口启动机器人端。 | 接收窗口持续出现这台设备的真实状态或图像，内容和现场一致。 |
| 动作空运行 | 停止前一步的程序。按指导启动本地联调样例和机器人端。使用指导中的动作空运行设置，让动作到达适配器，但保持适配器自身的空运行开启。 | 每收到一条观测，联调样例就发下一个已确认的测试动作，发完一组再从头开始。机器人端只记录拟执行的动作，设备保持静止。 |
| 本地真机验证 | 由现场人员核对设备初态、环境和停止条件，按指导显式开启现场测试，依次验证已确认的位置。测试结束恢复默认空运行。 | 能对应每个目标的实际反馈、执行顺序和停止情况。 |
| 平台联调 | 停止本地联调程序。在平台创建或选择对应的机器人实例，按指导获取该实例的连接配置，先以空运行接入。核对在线、观测和动作到达后，由现场人员验证声明支持的受控动作。 | 目标实例在线，能收到该设备的真实观测。云端动作和实际反馈可对应，支持范围写进验证记录。 |

只读接入也要交云侧样例和本地空运行验证结果。若当前只读入口会拒绝动作，写清用哪个测试入口检查循环发送和空运行，并附运行结果。完成标准是收到一条观测发一个动作，跑完一轮回到第一个，接收端能记录动作，设备保持静止。只读的云端视频按后文的上报要求录制。

空运行时如果设备出现非预期运动，现场人员应立即停止测试，并按厂商现场规程处理。任一步失败时，记录发生在哪一步、使用了哪项配置和看到的提示，解决后从该步复验。

## 第六步 整理材料并送审

恢复默认空运行，选定本次送审的交付标识。按下面的清单收齐文件和视频，让评审人员能按你的说明复现。用检查表自查后，通过接入方指定渠道提交。收到补件意见时，更新交付说明和受影响的验证记录，再提交复核。 [机器人接入通用评审检查表](acceptance-criteria.md)

### 先按厂商分组，再按型号整理

下方都用同一家厂商的「型号一」和「型号二」举例。硬件 Adapter 放在同一个厂商目录，配置和云侧联调样例用「厂商标识＋型号」命名。README 里每个型号写一行，告诉审核人用哪份配置、加载哪个 Adapter、运行哪个联调入口，以及到哪里看该型号的验证记录和视频。共用代码或联调脚本时，写清怎么选型号，以及证据对应哪一台。只有一个型号时，沿用这个结构，保留该型号的文件和索引即可。

### 厂商送审包目录示例

用控制台 SDK 开发时，源码沿用 SDK 的相对路径，手册、依赖和验证材料一起整理。

```text
<厂商标识>_r2c_delivery/
├── README.md                                # 逐型号索引配置、入口和证据
├── config/
│   ├── robot_<厂商标识>_<型号一>_config.yaml
│   └── robot_<厂商标识>_<型号二>_config.yaml
├── examples/
│   ├── <厂商标识>_<型号一>_cloud_adapter.py
│   └── <厂商标识>_<型号二>_cloud_adapter.py
├── src/r2c_sdk/robots/<厂商标识>/
│   ├── __init__.py
│   ├── <型号一>_hardware_adapter.py
│   └── <型号二>_hardware_adapter.py
├── samples/                                 # 最小样例，也可索引已有入口
├── docs/
│   ├── dependencies.md                      # 手册、依赖和安装说明
│   ├── validation_<型号一>.md
│   └── validation_<型号二>.md
└── videos/                                  # 按型号放视频，或给受控链接
    ├── <型号一>_debug.mp4
    └── <型号二>_debug.mp4
```

README 用相对压缩包根目录的路径，注明默认配置和运行目录。附上代码用到的辅助模块、安全位置数据、映射配置和测试数据。证据用链接提供时，注明型号、交付标识和片段时间。

### GitHub PR 候选代码目录示例

厂商先按上一节整理送审包。准备提 PR 时，再按目标分支要求整理代码、准备候选版本和与其绑定的技术审核记录。仍按上面的两个型号安排，配置、联调样例和工厂注册都能逐型号对上。下图是目标布局示例。

```text
cloudrobo-sdk-client/
└── packages/cloudrobo-r2c/
    ├── pyproject.toml                        # 登记两型号，按需声明依赖
    ├── examples/
    │   ├── <厂商标识>_<型号一>_cloud_adapter.py
    │   └── <厂商标识>_<型号二>_cloud_adapter.py
    ├── src/cloudrobo_r2c/
    │   ├── config/
    │   │   ├── robot_<厂商标识>_<型号一>_config.yaml
    │   │   └── robot_<厂商标识>_<型号二>_config.yaml
    │   └── robots/<厂商标识>/
    │       ├── __init__.py
    │       ├── <型号一>_adapter.py
    │       └── <型号二>_adapter.py
    └── tests/                               # 按实际需要提交测试
        ├── test_<厂商标识>_<型号一>_adapter.py
        └── test_<厂商标识>_<型号二>_adapter.py
```

采用工厂注册时，在 `pyproject.toml` 的 `r2c_sdk.adapters` 下登记型号入口。逐型号检查：配置里的 `hardware.type` 找得到对应注册名，注册名指向可导入的工厂，联调脚本也能选对型号。如果某型号的代码较多，就在厂商目录下加该型号的子目录，放入口、`__init__.py` 和实际依赖的模块。只在两个型号确实共用时才复用入口，并写清选择参数。

从独立 SDK 搬到仓库时，同步核对导入路径、配置引用和联调样例引用。交付说明标出候选分支或 commit（待审核的代码版本）。通过技术审核后，由获授权的提交人员向维护者确认的分支发起 PR。视频和受控附件走审核渠道，PR 只引用获准公开的摘要或链接。 [仓库中的 R2C 源码目录](https://github.com/huaweicloud/cloudrobo-sdk-client/tree/main/packages/cloudrobo-r2c) · [R2C 包配置与适配器注册 pyproject.toml](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/packages/cloudrobo-r2c/pyproject.toml) · [公开仓库贡献指南](https://github.com/huaweicloud/cloudrobo-sdk-client/blob/main/CONTRIBUTING.md)

### 交付清单

| 编号 | 交付项 | 准备要求 | 评审核对 |
| --- | --- | --- | --- |
| V01 | 交付说明与文件索引 | 填写待接入型号、联系人、交付标识、验证环境、支持范围和限制。索引三类代码的相对路径、必要配套文件和证据入口。 | R01 |
| V02 | 机器人配置 | 提供可使用的默认配置，说明部署时需要由使用方填写的信息。默认启用空运行。 | R01、R03、R04 |
| V03 | 联调样例 | 提供可运行的联调样例，标明至少三个经现场验证的安全位置。检查样例是否按观测依次循环发送动作、少于三个位置时报错，以及是否禁用了定时器循环发送。 | R01、R04、R05 |
| V04 | 硬件 Adapter 及配套文件 | 提供硬件 Adapter 或复用方案的工厂入口，以及实际依赖的模块、配置或数据。说明如何安装、启动和停止。 | R01、R03 |
| V05 | 产品与使用资料 | 提供产品和开发资料的文件或可访问链接，附可运行的最小样例或说明现有等效入口。 | R08 |
| V06 | 依赖与复现说明 | 写清所需设备、运行环境、额外组件、获取方式、安装顺序和验证步骤。受限组件注明授权获取渠道。 | R08 |
| V07 | 验证记录 | 分别记录真实观测、动作空运行、安全位置验证、平台联调的结果和证据入口。写明测试范围、通过条件和待补项。 | R03、R04、R05、R07 |
| V08 | 云端联调视频 | 提供可播放文件或审核人员可访问的受控链接，标记片段时段及对应交付标识。 | R06、R07 |
| V09 | 提交与分发范围 | 确认源码和附件可在约定范围提交或分享。需要受控交付的内容标明获取方式。 | R09 |

### 云端联调视频

审核必查的云端联调视频须展示本次送审的真实机器人与华为云 CloudRobo 平台的一次实际通信。画面应能定位设备，并看到平台收到该机器人上报的状态或图像。按本次声明的能力核对后续过程：只读接入记录到状态上报；声明云端下发动作时，核对云端发出、机器人端收到以及实际处理结果（空运行跳过执行，实机执行则核对设备反馈）。按时间或同一条消息的编号关联平台画面、设备画面或日志。

可以分段录制。交付时填写「型号与版本［填写］，视频文件或受控链接［填写］，平台接收设备状态［分:秒］，动作下发及处理［按声明的能力填写］」。已有本地演示可用于说明本地操作；云端联调一项请给出实际平台通信的片段。

### 交付说明模板

```text
厂商及待接入型号：
联系人及交付标识：
支持范围及已知限制：
机器人配置的相对路径、默认空运行设置：
云侧联调样例的相对路径、安全位置记录入口：
硬件 Adapter 或工厂入口、依赖模块和数据的相对路径：
目标仓库候选分支或 commit，以及在仓库内的文件路径（提交 PR 时）：
验证环境、产品资料及最小样例入口：
安装和验证步骤、依赖获取方式：
默认运行方式和现场验证条件：
真实观测、空运行、安全位置及平台联调的结果：
视频入口、片段时间及对应的证据：
评审待确认项、受限材料的访问方式：
```
