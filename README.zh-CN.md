# Longevity Skills · LONGEVIS 创作与产品交付

[English](README.md) | **简体中文** | [Wiki：公司介绍与使用指南](https://github.com/lijian19893333-boop/longevis-creative-production-skills/wiki)

**面向 Codex 与 AI Agent 的开源工作方法：Blender 三维建模、GLB 材质、科普视频、产品短剧、参考片转产品片、视频配乐、产品规格核对、融资路演 BP、设备 HMI、工程附图、软著申请材料和网站部署。**

十五个从 [LONGEVIS 朗静岛](https://www.longevis.net/) 日常工作中总结出来的开源 AI Agent Skill。我们自己使用，也在实际项目中不断调整和完善，希望这些经验能帮助到有相似需求的人。

每个 Skill 都有完整中英文指令。部分技能还提供参考文档、脚本或机器可读配置。按任务选一个安装即可。

## 关于 LONGEVIS 朗静岛

LONGEVIS 朗静岛是一家面向 biohacking（生物黑客）与 longevity（长寿健康）领域的硬件解决方案公司，提供恢复科技设备与空间整体配置方案。产品覆盖纯电冷冻舱、液氮冷冻舱、微高压氧舱、红外光能舱和干式漂浮床。我们的工作从实体产品延伸到产品设计、数字交互、科普内容、网站和项目交付。

这些 Skill 就来自这些日常工作。研发和交付设备的同时，我们需要根据参考图建立三维模型、校准材质和光感、用视频解释技术原理、准备演示资料、梳理控制屏交互、整理工程文档，以及上线和维护网站。

更多公司与产品信息，请访问 [LONGEVIS 朗静岛官网](https://www.longevis.net/)。合作、公司及 Skill 相关交流，欢迎联系 **[248234067@qq.com](mailto:248234067@qq.com)**；可复现的 Skill 问题与改进建议，请提交到 [GitHub Issues](https://github.com/lijian19893333-boop/longevis-creative-production-skills/issues)。

## 从日常工作中总结，再分享给大家

我们先从自己手头真正要完成的任务出发，在使用 AI Agent 的过程中不断调整指令，记录反复遇到的问题，梳理出完成任务所需的步骤和验收方法，再把这些经验整理成可复用的 Skill，根据需要配上参考文档、模板或辅助脚本。

这个过程可以概括为：**实际工作需求 → 日常使用与迭代 → 总结经验 → 提炼通用方法 → 开源分享**。

这些 Skill 记录了我们目前积累的工作方法。希望它们能帮其他开发者、设计师和团队推进自己的项目，也欢迎大家结合不同场景补充和改进。

## Skill 目录

| 中文入口 | English | 用途 |
|---|---|---|
| [科普视频](skills/longevity-science-video/SKILL.zh-CN.md) | [English](skills/longevity-science-video/SKILL.md) | 资料、机制分镜、旁白字幕与媒体验收 |
| [融资路演 BP](skills/longevity-roadshow-bp/SKILL.zh-CN.md) | [English](skills/longevity-roadshow-bp/SKILL.md) | 叙事、证据、可编辑页面与 PPTX 图片审计 |
| [产品三维与画册渲染](skills/longevity-product-3d-workflow/SKILL.zh-CN.md) | [English](skills/longevity-product-3d-workflow/SKILL.md) | A/B 方案、模型快照、批量渲染与图片打包 |
| [网站上线与维护](skills/longevity-website-launch/SKILL.zh-CN.md) | [English](skills/longevity-website-launch/SKILL.md) | 媒体、域名/HTTPS、上线和 SEO/GEO 验收 |
| [看图建模](skills/longevity-reference-product-modeling/SKILL.zh-CN.md) | [English](skills/longevity-reference-product-modeling/SKILL.md) | 多视图几何校准、轮廓比对、真实模型与本地查看器 |
| [材质与光感校准](skills/longevity-product-appearance-calibration/SKILL.zh-CN.md) | [English](skills/longevity-product-appearance-calibration/SKILL.md) | 材质、光照、GLB 配方与原生/网页显示核对 |
| [宝塔部署与回滚](skills/longevity-baota-website-ops/SKILL.zh-CN.md) | [English](skills/longevity-baota-website-ops/SKILL.md) | 静态/SSR 识别、持久数据、候选版本与公开验证 |
| [外观设计六视图](skills/longevity-design-patent-3d-workflow/SKILL.zh-CN.md) | [English](skills/longevity-design-patent-3d-workflow/SKILL.md) | 原生模型、六向方向、完整轮廓与图包一致性 |
| [设备控制屏与 APP](skills/longevity-chamber-app/SKILL.zh-CN.md) | [English](skills/longevity-chamber-app/SKILL.md) | 功能、设置、状态机、ACK/真实反馈与验收规范 |
| [技术交底与工程附图](skills/longevity-patent-drafting/SKILL.zh-CN.md) | [English](skills/longevity-patent-drafting/SKILL.md) | 事实、部件、文稿、标注与可编辑图源一致性 |
| [软著申请与撰写](skills/longevity-software-copyright/SKILL.zh-CN.md) | [English](skills/longevity-software-copyright/SKILL.md) | 模板对照、信息采集、功能说明、源码追溯与撰写师交接 |
| [产品短剧](skills/longevity-product-story-shorts/SKILL.zh-CN.md) | [English](skills/longevity-product-story-shorts/SKILL.md) | 让产品在剧情中发挥作用，核对台词节奏、人物接戏与有声分镜 |
| [参考片转产品片](skills/longevity-reference-product-video/SKILL.zh-CN.md) | [English](skills/longevity-reference-product-video/SKILL.md) | 拆解参考片的运镜、布光和转场，核对产品结构、成片与封面 |
| [视频配乐](skills/longevity-video-score/SKILL.zh-CN.md) | [English](skills/longevity-video-score/SKILL.md) | 按动作安排音乐进出，给台词留空间，检查导出混音 |
| [产品规格核对](skills/longevity-product-spec-sync/SKILL.zh-CN.md) | [English](skills/longevity-product-spec-sync/SKILL.md) | 比对多个入口的配置、单位和确认状态，检查历史报价文件是否变化 |

## 参与改进与命名迁移

欢迎用中文或英文[报告问题或提建议](https://github.com/lijian19893333-boop/longevis-creative-production-skills/issues/new/choose)，阅读[贡献指南](CONTRIBUTING.zh-CN.md)，并在[公开改进看板](https://github.com/users/lijian19893333-boop/projects/1)查看待办和进展。提交 PR 时，Actions 会检查目录、双语入口、文件链接、JSON/YAML、Python 语法，并运行 GLB、软著、产品规格核对和 PPTX 图片复用测试。

原有十项技能在 v0.4.0 将安装名从 `longevis-*` 改为 `longevity-*`。后续新增的技能沿用新前缀。已有用户请先备份本地改动，安装新文件夹，确认新会话识别新名称后，再移除旧文件夹，避免重复加载。旧版历史仍可从 Git 提交中找到。仓库 URL 保持不变，LONGEVIS 为项目维护品牌。

## 安装

先克隆仓库，将需要的单个文件夹复制到所用 Agent 的技能目录。Codex 常见位置是 `~/.codex/skills/`：

```sh
git clone https://github.com/lijian19893333-boop/longevis-creative-production-skills.git
cd longevis-creative-production-skills
mkdir -p ~/.codex/skills
cp -R skills/longevity-reference-product-modeling ~/.codex/skills/
```

复制前检查并备份同名目录。新会话中确认技能被识别。`SKILL.md` 为默认英文指令；完整中文版本在同目录的 `SKILL.zh-CN.md`。旧 `SKILL.en.md` 英文链接继续可用。输出语言按用户要求，未指定时沿用对话语言；其他 Agent 按其安装约定操作。

## 调用示例

### v0.6.0 新增的产品和视频工作方法

```text
使用 $longevity-product-story-shorts，围绕相机自拍写一场 18 秒的戏。
先交分秒剧本，核对倒计时和人物动作能不能对上。
```

```text
使用 $longevity-reference-product-video，把这条参考片的切点改成我的台灯分镜。
注意铰链和电源线的位置，换角度也别左右颠倒。
```

```text
使用 $longevity-video-score，给 12 秒的画面安排配乐。
第 5.60 秒要听清卡扣声，等台词说完再进音乐。
```

```text
使用 $longevity-product-spec-sync，以已确认的 CSV 为准，核对商城和报价导出表。
单独指出确认状态的变化，保留原文件。
```

用 Python 3.9 或更高版本可以运行[离线 CSV 示例](skills/longevity-product-spec-sync/SKILL.zh-CN.md)。

### 其他示例

```text
使用 $longevity-reference-product-modeling，根据参考图与已确认尺寸建立可编辑模型。
先核对轮廓和视图关系，交付原生文件、GLB、查看器与仍存在的差异。
```

```text
使用 $longevity-chamber-app，审阅当前控制屏的设置保存与掉线恢复。
区分需求、源码、模拟、通信和实机验证，不连接或驱动设备。
```

```text
使用 $longevity-baota-website-ops，检查网站发布候选和回滚方案。
从实际工程发现构建/启动入口，在已有授权范围内完成对应工作。
```

```text
使用 $longevity-software-copyright，对照撰写师模板检查已有材料。
补齐有依据的申请文档，核对源码范围，逐款列明剩余缺口。
```

## 工具、证据和公开范围

工作方法不等于工具安装、生产代码或成品生成器。视频仍需制作工程与音频工具，PPT 需可编辑制作用具，三维需原生模型工具，部署需实际项目和托管访问。详见英文依赖表及各 Skill 的说明。

公开版不含客户资料、真实产品模型、未公开发明、配方、内部控制协议、生产参数、服务器配置、账号或密钥。设备和专利 Skill 提供通用方法及空表；不表示某种产品已安全验证、某件申请已递交或获批。外部素材的许可需另行核对。

本次检查覆盖结构、链接、隐私模式、双语内容、部分合成脚本测试和场景评审。实际视频、产品渲染、生产部署、硬件联调和正式申请均须按具体项目验证。查看 [版本与验证范围](CHANGELOG.md) 和 [第三方许可](THIRD_PARTY_NOTICES.md)。

## 常见问题

### Longevity Skills 是什么？

这是由 LONGEVIS 朗静岛维护的十五项开源 AI Agent Skill。安装文件夹统一使用 `longevity-*` 名称，提供完整中英文指令、参考文档和部分辅助工具。[机器可读目录](catalog.json)列出了技能名称、入口和依赖。

### 谁在维护这个项目？

[LONGEVIS 朗静岛](https://www.longevis.net/)是一家面向 biohacking 与 longevity 领域的硬件解决方案公司，通过 [lijian19893333-boop GitHub 账号](https://github.com/lijian19893333-boop)维护本项目。这些方法来自我们自己的产品设计、内容制作、数字交互和交付工作。交流邮箱：[248234067@qq.com](mailto:248234067@qq.com)。

### 只有长寿健康或 biohacking 行业才能使用吗？

其他产品和行业也可以借鉴这些通用方法。例如，实体产品可使用看图建模流程，教育主题可使用科普视频流程，已授权的网站项目可使用发布检查方法。使用者需要提供自己的参考资料、已确认事实和工具环境。

### 可以用于商业项目吗？

仓库自有文档、脚本和示例采用 [MIT License](LICENSE)，按许可条款允许商业使用，需保留许可和必要声明。第三方代码与外部素材分别适用其原有条款，详见[第三方许可](THIRD_PARTY_NOTICES.md)。

### 在哪里反馈或参与改进？

可以通过[中英文反馈表单](https://github.com/lijian19893333-boop/longevis-creative-production-skills/issues/new/choose)提问或建议，阅读[贡献指南](CONTRIBUTING.zh-CN.md)，在[公开看板](https://github.com/users/lijian19893333-boop/projects/1)查看进展。[Wiki](https://github.com/lijian19893333-boop/longevis-creative-production-skills/wiki)汇总了公司背景、安装示例和技能入口。

## 许可与参与

本仓库自有文档、辅助脚本与示例采用 [MIT License](LICENSE)。查看器内第三方代码保留各自版权与许可，不转授品牌标志或外部项目资产权利。欢迎在 Issues 提交可复现问题，在 PR 中说明目的、输入、实际检查和依赖。
