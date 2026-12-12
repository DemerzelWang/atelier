<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/mark-dark.png">
    <img src="assets/mark.png" width="78" height="78" alt="Atelier">
  </picture>
</p>

<h1 align="center">Atelier · 创意工坊</h1>

<p align="center">
  把说不清的感觉，写成下一步能用的创作指令。<br>
  Turn a feeling into a creative brief you can use.
</p>

<p align="center">
  <a href="#中文">简体中文</a> · <a href="#english">English</a> ·
  <a href="examples/README.md">11 个样例 / Examples</a> ·
  <a href="https://github.com/DemerzelWang/atelier/releases">Releases</a> ·
  <a href="LICENSE">MIT</a>
</p>

## 中文

你看了一眼渲染图，知道自己喜欢朝霞，却说不清山为什么显得「油」。Atelier 帮你找出值得验证的原因，把该保留的细节和修改范围一起写进 Prompt。它也能从零构思、拆解参考片，或把一个创意分别写给建模、修图、剪辑和生成工具。

**你可以这样说**

```text
$atelier:visual-critique 霞光和构图我都喜欢，可近处的山像蜡。
帮我写给 Blender 的返修指令。先看静帧，别改天空。
```

**一份可能的成稿**

> 固定原相机、曝光和朝霞，先让主峰在中性哑光下出一张对照图。如果轮廓依然像并排的圆柱，先重组岩壁大折面和沟谷。如果哑光轮廓已经自然，保留几何，检查反光是否均匀覆盖了干湿不同、朝向各异的岩面。只改证据支持的部分。恢复原光后，给一张同机位全景和一处原尺寸局部，静帧到此为止。

### 安装到 Codex

需要 Git 和支持 `codex plugin` 的 Codex CLI。运行插件本身不用安装 Python、Node.js 或额外的媒体软件。

```sh
codex plugin marketplace add DemerzelWang/atelier
codex plugin add atelier@atelier-community
codex plugin list --marketplace atelier-community --json
```

在新对话里输入 `$atelier:creative-director`，或者用自然语言请求创作指导。已有其他来源的 Atelier 时，选一个来源即可。如果需要先审阅或固定版本，克隆仓库后用 `codex plugin marketplace add ./atelier` 替换第一条命令。

### 选一个入口

| 你现在想做什么 | 在 Codex 里输入 |
| --- | --- |
| 有想法，不知道怎么讲给工具听 | [`$atelier:creative-director`](skills/creative-director/SKILL.md) |
| 觉得成片不对劲，想保留优点、找问题 | [`$atelier:visual-critique`](skills/visual-critique/SKILL.md) |
| 研究别人的片子为什么有效，再用到自己的题材 | [`$atelier:reference-analysis`](skills/reference-analysis/SKILL.md) |
| 只有一种感觉，想比较几个方向 | [`$atelier:creative-exploration`](skills/creative-exploration/SKILL.md) |
| 想把一个方案改成不同工具各自能用的稿子 | [`$atelier:prompt-adapter`](skills/prompt-adapter/SKILL.md) |

```text
$atelier:creative-exploration 想拍一场重庆的雨，安静但不伤感。用两个具体画面帮我选方向。
$atelier:creative-director 只有车窗、步行和街景。帮我写一份 30 秒的旅行片剪辑委托，别编素材。
$atelier:reference-analysis 我附上了参考片。只借它揭示空间的时机，用在我的水乡短片里。
$atelier:prompt-adapter 将上面的方案改成中文建模委托、英文静帧和从该静帧起步的 6 秒视频指令。
```

默认用中文沟通，给执行 Agent 的委托用中文，给图像和视频模型的主稿用英文。你可以直接加「只要正文」「中英各一版」「你定」「不联网」或「只改我标出的部分」。需要根据作品作判断时，请同时提供原图、片段或文字描述。

[阅读全部样例](examples/README.md) · [下载可离线打开的中文手册](https://github.com/DemerzelWang/atelier/releases/latest/download/atelier-examples.html) · [下载插件 ZIP](https://github.com/DemerzelWang/atelier/releases/tag/v1.0.0)

<details>
<summary>预览离线手册</summary>

![离线示例册中，原始反馈与写给建模 Agent 的提示词并列呈现](docs/handbook.png)

</details>

### 能力边界与隐私

插件提供五套工作流程和 [14 份共用资料](references/index.md)。它输出创作方向、诊断和提示词，实际制作交给你选择的工具。示范稿供比较，效果由素材、宿主模型与下游工具决定。

插件没有常驻服务、遥测或后台偏好存储。对话、附件及联网由宿主管理，离线手册可以脱网使用。需要把已确认的偏好带到另一个项目时，可请它整理一张[审美卡片](references/taste.md)，自行决定是否保存。研究参考时会区分作者自述、可观察证据和推测。

### 开发与许可

使用 Python 3.10+ 和 PyYAML，在仓库根目录复测与打包。命令见下方[开发说明](#development)。核心工作流位于 [skills](skills)，专业资料位于 [references](references)，三个清单分别服务于可移植包、Codex 和 Claude 插件目录。发布 ZIP 仅含运行文件与 [MIT 许可证](LICENSE)。分享示例时请勿加入未授权素材、私人链接或账号信息。

---

## English

You like the sky in a render, but the mountains look oddly waxy. Atelier helps you work out what to test, which details to protect and how to brief the next tool. You can start from a feeling, an existing piece, a reference clip or a draft prompt.

### A quick example

```text
$atelier:visual-critique Keep the framing and the dawn sky. The mountains
look waxy. Give my Blender agent a revision brief in English. Stills only.
```

**One possible brief**

> Keep the camera, exposure and dawn light fixed. Render the main ridge once in neutral matte grey. If it still reads as a row of cylinders, break up the silhouette with broad rock faces and uneven gullies. If the shape holds up, keep the geometry and check whether a uniform sheen covers dry and wet faces alike. Change only what the test supports. Restore the original light and deliver a matched wide view and one full-size crop. Stop at stills.

### Install in Codex

Use Git and a Codex CLI that supports `codex plugin`. The plugin itself needs no Python, Node.js or media software.

```sh
codex plugin marketplace add DemerzelWang/atelier
codex plugin add atelier@atelier-community
codex plugin list --marketplace atelier-community --json
```

Start a new chat and mention `$atelier:creative-director` or describe the creative task. If you already installed Atelier from another source, use only one copy. To inspect or pin a version first, clone this repository, check out your chosen tag and replace the first command above with `codex plugin marketplace add ./atelier` from the parent directory.

### Choose a workflow

| What you have | What you need | Codex skill |
| --- | --- | --- |
| A rough idea | A production brief with a clear finish line | [`$atelier:creative-director`](skills/creative-director/SKILL.md) |
| A draft that feels off | A diagnosis, a focused test and a revision prompt | [`$atelier:visual-critique`](skills/visual-critique/SKILL.md) |
| A reference you love | An explanation and an original application | [`$atelier:reference-analysis`](skills/reference-analysis/SKILL.md) |
| A mood without a concept | Two or three scenes you can choose between | [`$atelier:creative-exploration`](skills/creative-exploration/SKILL.md) |
| One concept for several tools | Separate, consistent prompts for each destination | [`$atelier:prompt-adapter`](skills/prompt-adapter/SKILL.md) |

```text
$atelier:creative-exploration Show me two ways to film rain in a city. Quiet, but not sad. Reply in English.
$atelier:creative-director Write a 30-second edit brief in English using only my train window, walking and street footage.
$atelier:reference-analysis Study how the attached clip reveals scale. Apply that timing to a riverside scene. Reply in English.
$atelier:prompt-adapter Turn that scene into an English still prompt and a six-second video prompt starting from the still.
```

Atelier is Chinese-first. It defaults to Chinese for conversation and agent briefs, and English for image and video model prompts. Ask for English throughout, a bilingual pair, a single prompt with no preamble, or an offline analysis based only on your attachments. Include the relevant image, clip or notes when requesting a critique.

[Browse 11 authored examples (Chinese)](examples/README.md) · [Download the offline handbook (Chinese)](https://github.com/DemerzelWang/atelier/releases/latest/download/atelier-examples.html) · [Get the plugin ZIP](https://github.com/DemerzelWang/atelier/releases/tag/v1.0.0)

### Scope and privacy

Atelier ships five workflows and [14 shared references](references/index.md). It prepares creative direction, critique and prompts. Hand the resulting brief and necessary assets to your preferred production tools. The examples illustrate intent. Results depend on the source material, host and downstream model.

The plugin has no background service, telemetry or automatic preference store. Your host handles chat, attachments and web requests. The example handbook runs offline. You can request a [taste card](references/taste.md) and choose what to carry into another project. When analysing references, the workflows distinguish direct observations, creator statements and proposed techniques.

### Development

For source checks and packaging, use Python 3.10+ with PyYAML in a virtual environment.

```sh
python -m pip install -r requirements-dev.txt
python tools/package.py --check
python tools/package.py
python tools/handbook.py
```

Edit [workflows](skills) and [shared references](references) directly. Keep the portable, Codex and Claude manifest versions in sync. The check validates metadata and packaged links. The ZIP contains the runtime files and the [MIT license](LICENSE). The handbook builder reads [the sample cases](examples/cases.json) and generates the Markdown examples and a self-contained HTML file. Keep private paths, credentials and unlicensed media out of contributions.

[Codex plugin packaging](https://developers.openai.com/plugins/build/plugins) · [Agent skills](https://learn.chatgpt.com/docs/build-skills) · [MIT © 2026 DemerzelWang](LICENSE)
