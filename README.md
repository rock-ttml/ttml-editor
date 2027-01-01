<p align="center">
  <a href="https://rock-ttml.github.io/ttml-editor/"><img alt="TTML Editor" src="assets/logo-rounded.svg?v=2" width="104"></a>
</p>

<h1 align="center">TTML Editor</h1>

<p align="center"><strong>TTML 修改</strong> · 浏览器里的逐字歌词编辑工具</p>
<p align="center">注音 · 翻译 · 打轴 · 预览 · 一键贡献<br>单文件、免安装，手机、平板、电脑打开就能用</p>

<p align="center">
  <a href="https://rock-ttml.github.io/ttml-editor/"><img src="assets/nav-online.svg" alt="在线使用" height="30"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/releases/latest"><img src="assets/nav-download.svg" alt="下载发行版" height="30"></a>
  <a href="https://github.com/rock-ttml/ttml-lyrics"><img src="assets/nav-lyrics.svg" alt="歌词库" height="30"></a>
  <a href="https://github.com/rock-ttml/ttml-lexicon"><img src="assets/nav-lexicon.svg" alt="AI 词库" height="30"></a>
  <a href="https://modelscope.cn/studios/rockdev2003/ttml-editor"><img src="assets/nav-mirror.svg" alt="大陆镜像" height="30"></a>
  <a href="https://ttml-editor-e07.pages.dev"><img src="assets/nav-cloudflare.svg" alt="海外入口" height="30"></a>
  <a href="https://rock-ttml.github.io/ttml-editor/notice.html"><img src="assets/nav-notice.svg" alt="使用须知" height="30"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/wiki"><img src="assets/nav-wiki.svg" alt="Wiki" height="30"></a>
</p>

<p align="center">
  <a href="https://github.com/rock-ttml/ttml-editor/releases/latest"><img alt="最新发行版" src="https://img.shields.io/github/v/release/rock-ttml/ttml-editor?style=flat&label=release&color=2563eb&labelColor=1c1c24"></a>
  <a href="LICENSE"><img alt="许可证 AGPL-3.0" src="https://img.shields.io/badge/license-AGPL--3.0-2563eb?style=flat&labelColor=1c1c24"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/rock-ttml/ttml-editor?style=flat&color=2563eb&labelColor=1c1c24"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/commits/main"><img alt="最近更新" src="https://img.shields.io/github/last-commit/rock-ttml/ttml-editor?style=flat&label=updated&color=2563eb&labelColor=1c1c24"></a>
</p>

载入歌曲或歌词，在本机完成注音、翻译、打轴和预览，导出标准 TTML，或一键贡献到社区歌词库。不上传歌曲文件，不填 Key 也能用免费翻译与本地注音。

## v4.0.1

最新正式版 [v4.0.1](https://github.com/rock-ttml/ttml-editor/releases/tag/v4.0.1)，单文件附件 `TTML-Editor-v4.0.1.html`，旧版本全部保留。

- 注音全符号不误拦；日语拗音、助词、连读本地直接纠正
- 失败行内显示行号、原因与方案，一键上报当前模型只修该行；跳过不拦复制、贡献、导出
- 修复方案写入参考库，同类问题一键套用并自动改进识别，翻译同套
- 元数据与封面进入动态卡片；发行说明、审核通过、邮件改 SVG 卡片与小胶囊按钮
- 顶栏胶囊余额滚动数字与毛玻璃流畅动画，tokens 统计移到页脚

## 为什么用它

| | |
| --- | --- |
| **注音对得齐** | 逐词分段，与每个正文 span 的 begin/end 一一对齐，不跨段合并；歌名、创作者信息不注音 |
| **翻译不拼贴** | 整行语义理解，背景歌词同步翻译；本地词库命中不调用大模型，省 tokens |
| **失败能定位** | 单行失败不拖垮整首，显示行号、原因与一键修复，旧版保留，不反复重试耗时间 |

## 功能

| 模块 | 说明 |
| --- | --- |
| 载入 | 歌曲元数据、封面与内嵌 TTML 自动识别；多格式歌词按内容识别转 TTML；支持粘贴歌词 |
| 注音 | 国际语言与中国方言；本地词库优先，大模型只补缺；语言严格绑定，不串拼音 |
| 翻译 | 整行语义翻译，专名保留；免费翻译与多家大模型可选，配置加密保存在本机 |
| 打轴 | 逐字 / 逐行两种模式，背景行同列编辑，多行平滑跟随；触摸、键盘、大屏双栏 |
| 预览 | 歌词板逐字高亮、注音在上译文在下、背景歌词动画；歌曲卡片显示元数据与封面 |
| 导出 | 标准 TTML，注音 / 翻译成分可单独开关，覆盖可撤销，导出前自动对齐校验 |
| 歌词库 | 未登录可搜索、预览、下载；登录后一键贡献，自动查重，人工审核后合并发布 |
| 分享图 | 选 7–10 行歌词生成分享图，注音小字排在对应行上方 |

## 快速开始

1. 打开[在线版](https://rock-ttml.github.io/ttml-editor/)，或下载发行版单文件 HTML。
2. 载入歌曲文件、歌词文件，或粘贴歌词文本。
3. 生成注音 / 翻译，或进入打轴逐字对时间轴。
4. 在歌词板预览确认，导出 TTML，或一键贡献。

> 在线版可通过浏览器菜单「添加到主屏幕 / 安装应用」装机，离线也能打开已载入的内容。

## 格式支持

| 格式 | 载入 | 导出 | 说明 |
| --- | --- | --- | --- |
| TTML | ✓ | ✓ | 逐字时间、注音、翻译、背景歌词、元数据与封面 |
| LRC / ELRC | ✓ | — | 按内容识别，转为逐行或逐字 TTML |
| QRC / KRC / YRC | ✓ | — | 逐字时间轴保留 |
| SRT / ASS / VTT | ✓ | — | 字幕时间轴转歌词行 |
| 纯文本 | ✓ | — | 粘贴载入，配合打轴补时间 |

## 工作方式

- **本地优先**：载入、编辑、打轴、导出都在浏览器本机完成，不上传歌曲文件。
- **词库协同**：[TTML Lexicon](https://github.com/rock-ttml/ttml-lexicon) 提供注音与翻译词表，生成前只拉当前语言；本地命中不调用大模型。
- **大模型可选**：支持多家服务商，Key 只加密保存在本机浏览器，各站点互不共用。
- **审核发布**：贡献先提 Pull Request，人工批准后自动合并、建发行版并致谢，不自动合并未审内容。

## 版本与下载

| 渠道 | 适合谁 | 说明 |
| --- | --- | --- |
| [在线版](https://rock-ttml.github.io/ttml-editor/) | 所有人 | 始终最新，小步更新直接上线 |
| [正式版](https://github.com/rock-ttml/ttml-editor/releases/latest) | 求稳 | 单文件 `TTML-Editor-v版本号.html`，旧版本全部保留 |
| [预览版](https://github.com/rock-ttml/ttml-editor/releases) | 先行体验 | 新功能先行，标注 Pre-release |
| [大陆镜像](https://modelscope.cn/studios/rockdev2003/ttml-editor) | 大陆直连 | 魔搭创空间托管，手动同步，可能略晚 |
| [海外入口](https://ttml-editor-e07.pages.dev) | 海外访问 | Cloudflare Pages，随仓库自动部署 |

## 生态

TTML Editor 是 rock-ttml 生态的编辑端，四仓分工明确：

| 仓库 | 用途 |
| --- | --- |
| **ttml-editor**（本仓） | 编辑工具，单文件网页应用 |
| [ttml-lyrics](https://github.com/rock-ttml/ttml-lyrics) | 社区歌词库，搜索下载与一键贡献的归宿 |
| [ttml-lexicon](https://github.com/rock-ttml/ttml-lexicon) | AI 注音 / 翻译词库，每日自动扩充，[展示页](https://rock-ttml.github.io/ttml-lexicon/) |
| [ttml-github-login](https://github.com/rock-ttml/ttml-github-login) | 一键贡献的 GitHub 设备码登录代理 |

## 文档

- [使用须知](https://rock-ttml.github.io/ttml-editor/notice.html) — 操作说明、词库来源与授权、版本与获取
- [Wiki](https://github.com/rock-ttml/ttml-editor/wiki) — 进阶用法、格式说明、常见问题
- [发行版](https://github.com/rock-ttml/ttml-editor/releases) — 每版变更按类别逐条列明

<details>
<summary>常见问题</summary>

**不填 API Key 能用吗？**
能。本地注音与免费翻译不依赖 Key；大模型只在你主动配置后参与补缺与翻译。

**歌曲文件会上传吗？**
不会。载入、编辑、导出都在本机浏览器完成；只有你主动一键贡献时，歌词文件才会提交到歌词库审核。

**注音失败怎么办？**
失败行会显示行号与具体原因，可一键上报当前模型只修该行，或保留旧版、跳过该行；成功修复会沉淀进本地词库。

**大陆打不开在线版？**
用[大陆镜像](https://modelscope.cn/studios/rockdev2003/ttml-editor)，或下载正式版单文件离线使用。

</details>

## 开发

零框架、零构建，核心为单文件 `index.html`，克隆后直接起静态服务：

```bash
git clone https://github.com/rock-ttml/ttml-editor.git
cd ttml-editor
python3 -m http.server 8000
# 打开 http://localhost:8000
```

npm 包 `@rock-ttml/ttml-editor` 与容器镜像 `ghcr.io/rock-ttml/ttml-editor` 随发行版同步发布。改动请保持单文件结构，歌词板与板外 UI 隔离，不要顺手改歌词板样式。

## 贡献

欢迎贡献歌词、报告问题和提交代码。

**贡献歌词**（推荐）：在工具里登录 GitHub 一键提交即可，不用手动 Fork。查重按歌名 + 歌手，同一首歌覆盖更新保留原文件名；审核批准后自动合并发布并在发行说明致谢。

**报告问题**：开 [Issue](https://github.com/rock-ttml/ttml-editor/issues) 时请附上截图、歌词样本、所用模型与失败行号，能定位到行的问题修得最快。

**提交代码**：Fork 后提 Pull Request，一次只改一处，说明改动范围与验证方式；涉及注音 / 翻译逻辑的，请附样本行前后对比。

## 鸣谢

打轴交互参考 [LunaBeat](https://github.com/2755337087/LunaBeat) 与 amll 工具；词库数据来源与授权见[使用须知](https://rock-ttml.github.io/ttml-editor/notice.html)。

## 许可证

[AGPL-3.0](LICENSE) © rock-ttml
