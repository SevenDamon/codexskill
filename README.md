# Codex Skills

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

可复用的 Codex Skills 合集，覆盖培训设计与材料制作、教育宣传视觉、证件照处理、内容配图、全息卡片、短视频制作、产品立项与小红书图文卡片。除注明已迁移的入口外，每个 Skill 目录都可单独安装；请复制整个目录，而不只是 `SKILL.md`。

`html-ppt-author` 已迁移至 [HTML-PPT-Toolkit](https://github.com/SevenDamon/HTML-PPT-Toolkit)，本合集仅保留迁移说明，不再提供该 Skill 的安装文件。

## Skills 介绍表

| Skill | 介绍与适用场景 | 输入 → 输出 | 主要依赖 | 使用方法 |
| --- | --- | --- | --- | --- |
| [培训设计与材料制作](training-design-production/) | 面向学校、科技馆等场景，协作设计培训方案、逐页文案并制作或修订配套材料 | 培训需求、既有课件与素材 → 方案、逐页设计稿及按需制作的 PPTX / HTML / 讲义等 | 可使用 skill 的 Agent；实际文件制作另需相应格式工具 | [培训设计与材料制作使用方法](#培训设计与材料制作使用方法) |
| [教育宣传海报与名片](education-promo-visuals/) | 从讨论内容制作教师 AI 业务的训练营海报或个人宣传名片，内含用户品牌资料 | 用途、文案及发布渠道 → 可编辑源文件、PNG | 可使用 skill 的 Agent；实际出图需可用的设计与渲染工具 | [教育宣传视觉使用方法](#教育宣传视觉使用方法) |
| [id-photo](id-photo/) | 人像抠图、换底、构图裁切及体积压缩，适合报名照和学籍照制作 | 正面人像及规格 → JPG / 透明 PNG，可批量多规格 | Python 3.10+、NumPy、Pillow、ONNX Runtime、U²-Net 模型 | [证件照使用方法](#id-photo) |
| [video-use](video-use/) | 基于逐字稿剪辑、拼接、配字幕；社交视频封面默认提供 16:9、4:3 横版和 3:4 竖版 | 视频素材及目标 → 成片、字幕、剪辑清单及所需封面 | FFmpeg / FFprobe、Python；新转录需 ElevenLabs API key；生成式封面需图片生成工具 | [视频剪辑使用方法](#video-use) |
| [chinese-talking-head-recut](chinese-talking-head-recut/) | 将散乱中文长口播按独立主题重组，处理口误、重复和话题跳跃 | 原视频及目标 → 竖屏短视频、字幕和封面 | 外部 `video-use` skill、FFmpeg / FFprobe、Python / Pillow；新转录需 ElevenLabs API key | [口播重剪使用方法](#chinese-talking-head-recut) |
| [damon-zhihu-image](damon-zhihu-image/) | 根据文章语义生成知乎配图，支持摄影合成、扁平插画、极简白底和手绘速写 | 文章段落及风格 → 默认 16:9、2K 配图 | Node.js / npx、Bun（通过 npx 运行）、火山方舟 API key | [知乎配图使用方法](#damon-zhihu-image) |
| [html-ppt-author（已迁移）](html-ppt-author/) | 可编辑 HTML 演示稿 Skill，已与工具箱统一维护 | 大纲或已有 HTML → 可编辑 HTML 演示稿 | 依赖与安装要求见新仓库 | [新仓库安装说明](https://github.com/SevenDamon/HTML-PPT-Toolkit/tree/main/skill-package/html-ppt-author) |
| [holo-card-studio](holo-card-studio/) | 制作可拖动的全息镭射卡和双图光栅卡；全息卡可选导出社群分享视频 | 卡片设定与素材 → Blender 工程、交互网页、渲染图；可选 MP4 | Python / Pillow、Node.js / npm、Blender；视频导出另需支持录制的浏览器与 FFmpeg | [全息卡使用方法](#holo-card-studio) |
| [product-kickoff-review](product-kickoff-review/) | 编码前审查付费意愿、定价、持续付费和 AI 辅助交付风险，再定义 MVP | 产品想法及业务背景 → 立项判断、MVP、PRD / 文档 / TODO 规划 | 可使用 skill 的 Agent；基础审查无需额外 API key | [立项审查使用方法](#product-kickoff-review) |
| [story-video-director](story-video-director/) | 将故事或课文分解为可审阅的视觉事件，管理人物、场景、姿态和镜头连续性 | 故事、对白或场景描述 → 一致性卡、分段表、导演板及 Seedance 提示词 | 规划阶段使用 Agent；实际出图、生成视频需另备对应工具 | [故事导演使用方法](#story-video-director) |
| [xhs-longform-cards](xhs-longform-cards/) | 将中文长文整理为小红书多图卡片，提供本地预览和 PNG 导出工具 | 中文长文 → 默认 450×600 PNG 卡片及本地预览 | Node.js、npm、Puppeteer 及可用浏览器环境 | [图文卡片使用方法](#xhs-longform-cards) |

## 安装与调用

先克隆仓库，再按需安装。下面以 `id-photo` 为例，安装其他 skill 时替换目录名即可。更新已有安装前先备份本地修改。

### Windows PowerShell

```powershell
git clone https://github.com/SevenDamon/codexskill.git
cd codexskill
$skillName = "id-photo"
$skillsRoot = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME "skills" } else { Join-Path $env:USERPROFILE ".codex\skills" }
$destination = Join-Path $skillsRoot $skillName
New-Item -ItemType Directory -Force $destination | Out-Null
Copy-Item -Path ".\$skillName\*" -Destination $destination -Recurse -Force
```

### macOS / Linux

```bash
git clone https://github.com/SevenDamon/codexskill.git
cd codexskill
skill_name="id-photo"
skills_root="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills_root/$skill_name"
cp -R "./$skill_name/." "$skills_root/$skill_name/"
```

安装后重新开启 Codex 对话；若技能列表未刷新，重启客户端。下面的 `$skill-name` 是在 **Codex 对话框**输入的调用方式，不是终端命令。脚本命令示例均以仓库根目录为起点，除非另有说明。

## 各 Skill 的使用方法

### 培训设计与材料制作使用方法

目录名和调用标识是 `training-design-production`，Codex 中显示为“培训设计与材料制作”。适用于学校、科技馆等机构的培训、工作坊与教育活动，覆盖需求梳理、目标与时间安排、素材和交互规划、逐页设计、文件制作、局部修订与复盘。详见 [SKILL.md](training-design-production/SKILL.md) 和 [工作流程SOP](training-design-production/references/工作流程SOP.md)。

安装时请复制整个 `training-design-production/` 目录，保留四份工作模板、示例、参考文档、素材和脚本。可以直接在浏览器中打开 [逐页审阅示例](training-design-production/assets/review.html) 的本地副本。按项目生成独立 HTML 需要 Python 3.9+，仅使用标准库。参见[审阅与试读说明](training-design-production/references/逐页审阅与试读.md)。

#### 培训技能版本与回退

版本标签只对应本技能。需要回退时，先在审阅页备份已有批注和改稿，再下载目标版本的源码包并解压。把当前安装的 `training-design-production` 文件夹完整备份到技能目录之外，随后将目标版本中同名文件夹完整放入原位置，避免旧版混入新文件。其他技能不动。重新打开 Codex 对话验证。

| 版本 | 记录 |
| --- | --- |
| [v1.1.0](https://github.com/SevenDamon/codexskill/tree/training-design-production-v1.1.0/training-design-production) | 新增离线逐页审阅和修改迁移、讲师逐字稿与过渡试读。补充实践顺序、综合案例取舍、现场失败预演及手改版本核对。 |
| [v1.0.0](https://github.com/SevenDamon/codexskill/tree/training-design-production-v1.0.0/training-design-production) | 本次升级前的完整基线，包含原工作流程、策略库、模板及科学展馆背景。 |

#### 培训设计协作

**协作方式：**

- 从已有讨论和材料提取需求，区分教学设计、上屏内容与讲师备注；保留已确认的具体方法、条件、因果、标题和提示词。
- 优先核对并复用既有课件和配图；使用最新手改版进行局部修订，保护无关内容。
- 根据当前阶段推进；要求“先方案”“先逐页稿”时不提前制作成品，明确授权制作后不重复索取已有确认。
- 大纲后审核主线与结构，逐页稿完成后复审内容连续性；共用八项审校标准、问题分级和通过条件，结构调整后复查相关部分，不增加逐页审批。
- 输出格式由使用者选择，**PPTX、HTML 均不设默认**；未指定时在实际制作前确认。技能提供流程和模板，实际生成、渲染及交互验证需要可用的相应格式工具，不能把设计图当成已实现的功能。

**调用示例：**

```text
使用 $training-design-production，为一场新培训梳理需求和方案。
对象：<受众及基础>；主题：<主题>；人数：<人数>；时长：<时长>。
现场条件：<设备、网络、场地和协助人员>。
已有材料：<课件与素材路径>。
先给方案和逐页设计稿，暂不制作PPT；输出格式稍后由我选择。
```

已有明确方案时，可以直接指定下一步：

```text
使用 $training-design-production，根据已确认的逐页文案制作可编辑PPTX。
采用我提供的最新手改版和模板，保留已审文字、提示词及无关页面。
交付前检查页面排版、链接、二维码和实际可验证的交互，并说明未验证项。
```

每场培训的素材、学员数据、修改备份和成果保存在各自项目目录。技能包提供通用规则、模板、示例和可复用工具。

### 教育宣传视觉使用方法

目录名和调用标识是 `education-promo-visuals`，Codex 中显示为“教育宣传海报与名片”。它根据当次传播目标和确认文案，设计训练营海报或个人宣传名片，并检查数字、可读性和最终导出图。可先讨论结构，也可在内容明确时直接出图。详见 [SKILL.md](education-promo-visuals/SKILL.md)。

本 skill 是段帅卫的个人版本，包含截至 2026 年 11 月的品牌资料，**公开仓库不附带人像文件**。需要人物形象时，请在对话中提供照片或自行在本机 `assets/portrait.png` 放入已获授权的照片。换人使用时应替换 `references/brand-and-examples.md`；每次发布前仍需核对日期、价格、资历和联系方式。

**调用示例：**

```text
使用 $education-promo-visuals，为下期教师 AI 训练营做一张朋友圈竖版海报。
主题：<主题>；时间：<日期>；适合人群：<人群>；报名方式：<方式>。
先检查文案和信息层级，再交付可编辑源文件与 PNG。
```

### video-use

对话驱动的视频剪辑技能，支持逐字转录、按词边界剪切、多段拼接、音频淡化、字幕与检查。按上面的通用安装方法复制整个 `video-use/` 目录；依赖与转录配置参见随附的 [上游说明](video-use/README.md) 和 [安装说明](video-use/install.md)。API 凭据仅在本机配置。

本仓库版本在用户请求社交视频封面、但未指定比例时，默认一并交付：

| 比例（宽:高） | 方向 | 示例尺寸 |
| --- | --- | --- |
| 16:9 | 横版 | 1920×1080 |
| 4:3 | 横版 | 1600×1200 |
| 3:4 | 竖版 | 1080×1440 |

指定比例或数量时，以明确要求为准。各版独立安排构图，保留已确认文案与角色形象；不能拉伸或裁掉重要内容。这些是封面交付预设，具体平台发布入口有尺寸要求时应按该要求处理。

在 Codex 对话中调用：

```text
使用 $video-use 剪辑这些视频，并制作封面。
```

来源：[browser-use/video-use](https://github.com/browser-use/video-use)，基于提交 `92c2b34e44c205cbc2acae7f6ca7c1c219d5dd66`。本次仅在 `SKILL.md` 中追加封面交付规则，其他上游文件保持该提交原样；保留 [Browser Use 的 MIT 许可证](video-use/LICENSE)。

### id-photo

自动抠人像、换纯色底、按头部比例裁切，并尝试压缩到指定大小。支持内置尺寸、RGB 自定义底色和一次输出多规格。详细说明见 [README](id-photo/README.md)，处理边界见 [技术参考](id-photo/references/technique.md)。

**准备：** 安装 Python 3.10+ 和依赖：

```bash
python -m pip install numpy onnxruntime Pillow
python id-photo/scripts/idphoto.py --list
```

首次实际处理会下载 U²-Net 模型（约 168 MiB），默认缓存到 `~/.workbuddy/models/u2net.onnx`；这是原工具的共享缓存位置，在 Codex 下也保留。可通过 `--model` 指向其他位置的模型文件。模型就绪后，脚本在本机处理照片。

**在 Codex 中调用：**

```text
使用 $id-photo，把附件中的正面半身照处理成 236×315 像素的证件照，
底色 RGB(67,142,219)，JPG，不超过 60KB，不做肤色美白。
请检查头顶留白、肩部完整度、头发边缘、实际尺寸及文件大小，输出到指定目录。
```

**也可直接运行：**

```bash
python id-photo/scripts/idphoto.py --src photo.jpg --spec "236x315@67-142-219" --out out.jpg --max-kb 60
python id-photo/scripts/idphoto.py --src photo.jpg --spec "一寸+蓝,二寸+白,学籍照+淡蓝" --outdir ./out
python id-photo/scripts/idphoto.py --src photo.jpg --spec "600x800" --out transparent.png
```

**注意：** 内置“一寸”为 236×315，“一寸标准”为 295×413，“学籍照”为 358×441；这些是工具预设，不代表所有单位的要求。请优先提供接收方要求的像素、底色、格式和体积。默认 `--gamma 0.68` 会整体提亮，`--gamma 1` 可关闭；`--skin-gamma` 仅在需要肤色美白时启用。全身照、侧脸、遮挡或复杂背景容易失败；压缩后仍可能超限，必须核验成品。工具不能保证通过报名或证件审核。

### chinese-talking-head-recut

先从逐字稿识别独立选题，再重排钩子、证据、结论与 CTA；确认结构后进行词边界剪切，生成中文字幕、关键词和封面。适合未写稿的一镜到底中文口播，不适合以屏幕操作为主的课程录屏。详见 [SKILL.md](chinese-talking-head-recut/SKILL.md)。

**准备：** 另行安装 [video-use](https://github.com/browser-use/video-use)，配置 FFmpeg / FFprobe、Python / Pillow。只有新转录需要 ElevenLabs API key，已有缓存逐字稿可复用。

**调用示例：**

```text
使用 $chinese-talking-head-recut 处理这段中文长口播：<视频路径>。
面向初学者，拆成 2～3 条独立主题的竖屏短视频，每条约 60～90 秒。
先提供选题和重组结构供我确认，再剪辑；去掉口误、重复、铃声和无关支线。
最终交付字幕、关键词高亮、封面和成片，并核对标题中的数量承诺。
```

### damon-zhihu-image

先理解文本含义并选择风格，再调用内置 Seedream 脚本生成图片。详见 [SKILL.md](damon-zhihu-image/SKILL.md)。

**准备：** 安装 Node.js（含 `npx`），在用户目录 `.damon-skills/.env` 中设置：

```dotenv
ARK_API_KEY=replace-with-your-volcengine-ark-api-key
```

创建 `.damon-skills/damon-imagine/EXTEND.md`，内容如下：

```yaml
---
version: 1
default_provider: seedream
default_quality: 2k
default_aspect_ratio: 16:9
---
```

Windows 用户目录通常是 `C:\Users\<用户名>`，macOS / Linux 为 `$HOME`。API key 仅保存在本机；已有配置请追加或修改对应字段，不要覆盖其他密钥。该 skill 会调用外部图片 API，需有可用额度。

**调用示例：**

```text
使用 $damon-zhihu-image，为下面这段知乎回答生成一张 16:9 配图。
风格选极简白底，不在图上叠加文字，突出“学习路径的选择”。
正文：<粘贴回答段落及必要上下文>
```

![知乎配图示例](damon-zhihu-image/assets/cover.png)

### html-ppt-author

已迁移至 [HTML-PPT-Toolkit](https://github.com/SevenDamon/HTML-PPT-Toolkit)，Skill、共享编辑器与 Windows 工具箱在新仓库统一维护。

请按 [新仓库的 Skill 安装与使用说明](https://github.com/SevenDamon/HTML-PPT-Toolkit/tree/main/skill-package/html-ppt-author) 获取完整安装包。此合集的 `html-ppt-author/` 仅保留迁移 README，不适用上面的通用复制安装命令。已安装的 Skill 不会因本次清理被卸载，后续升级请从新仓库获取。

### holo-card-studio

基于 [EverettFish/holo-card-studio](https://github.com/EverettFish/holo-card-studio) 的完整卡片 skill，保留原 MIT 许可证；本仓库加入了**可选的全息卡视频导出**。默认生成可拖动网页、Blender 工程和静态渲染图。视频会录下网页中的流光、转动和翻面，适合直接发到社群；MP4 不支持观众自行拖动。详见 [skill 说明](holo-card-studio/SKILL.md)和[中文使用说明](holo-card-studio/README.md)。

**调用示例：**

```text
使用 $holo-card-studio 做一张中秋祝福镭射卡，并额外导出适合发社群的 MP4。
请检查视频里的正反面文字、流光与翻面效果。
```

**视频导出：** 完成全息路线的项目后，在 `<project>/web` 运行 `node server.mjs`，打开本地 `/capture.html` 点击“录制动态卡片”，再从仓库根目录运行：

```powershell
python holo-card-studio/scripts/export_video.py --project <project-dir>
```

默认输出 `<project>/share-video.mp4`；FFmpeg 不在 PATH 时传入 `--ffmpeg <可执行文件>`。这一步目前仅支持全息路线，且需要浏览器支持 `canvas.captureStream` 和 `MediaRecorder`。

### product-kickoff-review

面向非技术创始人和依赖 AI 构建产品的人。先判断谁付钱、为什么付钱、能否持续付钱，再检查交付风险；通过后才进入 MVP 和项目文档。详见 [SKILL.md](product-kickoff-review/SKILL.md)。

**准备：** 提供目标客户、痛点、现有替代方案、定价假设、预算和时间限制。基础流程无需安装额外运行时。

**调用示例：**

```text
使用 $product-kickoff-review 审查这个产品想法，先不要写代码。
产品：<一句话描述>；付费客户：<客户群>；痛点：<具体问题>。
现有替代方案：<方案>；定价假设：<价格>；预算与时间：<限制>。
先判断最可能失败的原因和需要验证的商业假设。
如果值得继续，再定义最小 MVP、PRD、文档结构和 TODO。
```

商业审查可能得出暂缓或缩小范围的结论；它不等于市场需求已经被验证，也不适用于已明确范围的小修复。

### story-video-director

将课文、故事、对白或短片构想变成分阶段的视频制作材料，重点是人物、道具、场景、声音和镜头连续性。详见 [README](story-video-director/README.md) 和 [SKILL.md](story-video-director/SKILL.md)。

**准备：** 一段故事或场景描述即可开始；参考图片、音频和上一段尾帧可在后续补充。明确用途、风格、改编尺度和生成模式。实际图片、视频生成工具需另行准备。

**调用示例：**

```text
使用 $story-video-director，将以下故事规划成 4 段 AI 视频。
用途：课堂导入；风格：克制电影感；改编尺度：基本忠实原文。
先做可视化可行性诊断、人物与场景一致性卡和分段表。
我选择片段后，再生成导演板提示词和 Seedance 提示词。
当前只做导演板，最终时长待生成模式和音频确认。
故事：<粘贴原文>
```

交付的是制作规划和提示词，不能把它理解成一键生成成片。多段视频先锁定一致性资产，再制作分段提示词；时长按该 skill 中的生成模式约束确认。

### xhs-longform-cards

把中文长文拆成开场、核心内容和收尾卡片，默认输出 450×600 PNG；HTML 用于预览和截图。内置复古知识手账、极简现代、清新治愈手绘、可爱涂鸦、孟菲斯几何五种样式。详见 [SKILL.md](xhs-longform-cards/SKILL.md)。

**调用示例：**

```text
使用 $xhs-longform-cards，把下面长文整理成 5 张小红书知识卡片。
使用极简现代风格，每张只表达一个要点，尺寸 450×600。
最终交付 PNG 图片和本地预览，检查中文显示及文字溢出。
正文：<粘贴长文>
```

**需要可反复使用的本地工具时：** 先安装 Node.js，再在仓库根目录执行。目标目录请选择新目录，脚手架拒绝覆盖同名文件。

```powershell
node xhs-longform-cards/scripts/scaffold.js ../my-xhs-cards
cd ../my-xhs-cards
npm.cmd install
node server.js
```

macOS / Linux 将 `npm.cmd install` 改为 `npm install`。打开 `http://localhost:3000` 预览，下载单张或全部 PNG。首次安装依赖可能需要下载浏览器；长文应先压缩或拆页，避免固定画布溢出。

### xhs-live-recut

`xhs-live-recut` 用于把中文教学直播回放、课程录屏拆成独立短视频，保留原画面与原声。流程包含选题、来源映射、结构确认、试剪、画面与声音核验，以及封面手机缩略图检查。

技能会在对应阶段询问是否加入配合讲解的语义动效、16:9／4:3／3:4封面及真实人像，以及视频号、小红书、抖音的发布标题、简短说明和末尾话题。同系列已确认的设置会继续沿用。标题按用户确认的上限核对，可复用的视频号16字、小红书和抖音20字设置保存于项目配置。具体流程见[可选动效、封面与发布配套](xhs-live-recut/references/optional_packaging.md)。

发布文案可整理为 `publish-package.json`，使用 `python xhs-live-recut/scripts/validate_publish_copy.py <文件路径>` 检查平台覆盖、标题字数、说明和话题字段。

封面可使用 `scripts/make_screen_cover.py`（16:9）或 `scripts/make_portrait_cover.py`（3:4）。公开仓库只提供代码和文字风格指南；用户从 Canva/小红书收集的 8 张参考截图不在这里。获授权的设备可从私有仓库 `SevenDamon/codexskill-cover-references` 安装这些可选图片。没有私有图片时，skill 仍可根据文字指南和新提供的参考图工作。

安装公开 skill：

```powershell
Copy-Item -Recurse -Force .\xhs-live-recut "$env:USERPROFILE\.codex\skills\xhs-live-recut"
```

运行封面脚本需要 Python、Pillow、FFmpeg（视频帧输入时）及可用的中文字体；视频合成流程另需 HyperFrames。私有图片的跨电脑安装步骤见私有素材仓库的 README。

## 仓库结构

```text
skill-name/
  SKILL.md          # 技能名称、触发条件与工作流程（必需）
  README.md         # 面向使用者的说明（可选）
  agents/           # Agent 元数据（可选）
  references/       # 按需阅读的参考资料（可选）
  scripts/          # 执行脚本（可选）
  assets/           # 模板与静态素材（可选）
```

只安装需要的 skill。仓库不包含外部 API 凭据、U²-Net 模型、用户原始素材或生成结果；各项依赖按对应 skill 配置。

## 开源许可证

除另有说明的内容外，本仓库的代码、技能文档和随附素材采用 [MIT License](LICENSE)，版权归 SevenDamon 所有。允许使用、复制、修改、分发和商业使用；分发副本或实质性部分时，须保留版权声明与许可证正文。软件按原样提供，不附带担保。

- 每个可安装的 Skill 目录均附有 `LICENSE`，单独复制或分发 Skill 时请一并保留；仅保留迁移说明的目录不属于安装包。
- `video-use/` 源自 Browser Use，保留其原始 MIT 许可证与版权声明；本仓库附加的封面规则不改变上游文件的版权归属。
- `xhs-longform-cards/assets/local-card-app/` 已声明使用 ISC，继续按该目录中的 [ISC License](xhs-longform-cards/assets/local-card-app/LICENSE) 授权；其 `package.json` 的许可证字段保持不变。
- 外部依赖、另行下载的模型权重、API 服务及用户提供的素材适用各自许可证或服务条款，本仓库的 MIT 许可证不改变这些授权。
- `html-ppt-author` 的代码及完整安装包已迁移至 [HTML-PPT-Toolkit](https://github.com/SevenDamon/HTML-PPT-Toolkit)，请遵循新仓库随包许可证；本合集只保留迁移说明。

安装说明中的目录复制应包含许可证文件；分享小红书本地应用时，也须保留其内置 ISC 许可证。
