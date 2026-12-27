<p align="center"><img alt="TTML 修改" src="assets/hero-white-v3.svg" width="920"></p>

<p align="center">
  <a href="https://rock-ttml.github.io/ttml-editor/"><img alt="在线使用" src="assets/buttons/online-white-v1.svg" height="36"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/releases/latest"><img alt="下载最新版" src="assets/buttons/download-white-v1.svg" height="36"></a>
  <a href="https://rock-ttml.github.io/ttml-editor/notice.html"><img alt="使用须知" src="assets/buttons/notice-white-v1.svg" height="36"></a>
  <a href="https://github.com/rock-ttml/ttml-lyrics"><img alt="歌词仓库" src="assets/buttons/lyrics-white-v1.svg" height="36"></a>
  <a href="https://t.me/ttmlxiugai"><img alt="Telegram" src="assets/buttons/telegram-v3.svg" height="36"></a>
</p>

<p align="center">
  <a href="https://github.com/rock-ttml/ttml-editor/releases/latest"><img alt="最新发行版" src="https://img.shields.io/github/v/release/rock-ttml/ttml-editor?style=flat&label=%E7%89%88%E6%9C%AC&color=fa2c55&labelColor=ffffff"></a>
  <a href="LICENSE"><img alt="许可证 AGPL-3.0" src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-AGPL--3.0-fa2c55?style=flat&labelColor=ffffff"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/rock-ttml/ttml-editor?style=flat&label=Stars&color=fa2c55&labelColor=ffffff"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/network/members"><img alt="Forks" src="https://img.shields.io/github/forks/rock-ttml/ttml-editor?style=flat&label=Forks&color=fa2c55&labelColor=ffffff"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/issues"><img alt="Issues" src="https://img.shields.io/github/issues/rock-ttml/ttml-editor?style=flat&label=Issues&color=fa2c55&labelColor=ffffff"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/commits/main"><img alt="最近提交" src="https://img.shields.io/github/last-commit/rock-ttml/ttml-editor?style=flat&label=%E6%9C%80%E8%BF%91%E6%8F%90%E4%BA%A4&color=fa2c55&labelColor=ffffff"></a>
  <a href="https://github.com/rock-ttml/ttml-editor"><img alt="仓库大小" src="https://img.shields.io/github/repo-size/rock-ttml/ttml-editor?style=flat&label=%E4%BB%93%E5%BA%93%E5%A4%A7%E5%B0%8F&color=fa2c55&labelColor=ffffff"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/releases"><img alt="下载量" src="https://img.shields.io/github/downloads/rock-ttml/ttml-editor/total?style=flat&label=%E4%B8%8B%E8%BD%BD%E9%87%8F&color=fa2c55&labelColor=ffffff"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/graphs/contributors"><img alt="贡献者" src="https://img.shields.io/github/contributors/rock-ttml/ttml-editor?style=flat&label=%E8%B4%A1%E7%8C%AE%E8%80%85&color=fa2c55&labelColor=ffffff"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/actions/workflows/update-changelog.yml"><img alt="更新日志工作流" src="https://img.shields.io/github/actions/workflow/status/rock-ttml/ttml-editor/update-changelog.yml?style=flat&label=%E6%9B%B4%E6%96%B0%E6%97%A5%E5%BF%97&color=fa2c55&labelColor=ffffff"></a>
</p>

<p align="center"><sub>v3.0.8 · GitHub Pages 为最新版 · EdgeOne 暂时是旧版</sub></p>

<p align="center"><a href="https://github.com/rock-ttml/ttml-editor/releases/tag/v3.0.8"><img alt="v3.0.8" src="assets/release-v308-v3.svg" width="920"></a></p>

浏览器里就能用的歌词助手：载入歌曲或歌词，注音、翻译、打轴、逐行编辑都在本机完成，再导出或一键贡献到歌词仓库。单文件工具，不用安装。

## 目录

- [快速开始](#快速开始) · [能做什么](#能做什么) · [工作流](#工作流) · [技术栈](#技术栈) · [架构](#架构) · [本地开发](#本地开发)
- [部署与版本](#部署与版本) · [更新日志](#更新日志) · [鸣谢](#鸣谢) · [联系](#联系) · [支持与反馈](#支持与反馈) · [开源与贡献](#开源与贡献)

## 快速开始

1. 打开[在线使用](https://rock-ttml.github.io/ttml-editor/)（GitHub Pages 为最新版），或从[发行版](https://github.com/rock-ttml/ttml-editor/releases/latest)下载单文件离线用。EdgeOne 入口暂时是旧版。
2. 载入歌曲文件或歌词文件，也可以直接粘贴歌词。歌曲的元数据与内嵌 TTML 会自动识别载入；LRC / QRC / KRC / YRC / SRT / ASS / VTT 按内容识别转 TTML。
3. 在处理区生成注音或翻译，或点「开始打轴」逐字 / 逐行对时间轴；逐行编辑里改单行。
4. 在歌词板预览逐字效果，确认后复制、导出，或登录 GitHub 一键贡献。搜索歌词不用登录。

手机、平板、电脑都能用，界面繁體可切换（歌词不跟随）。详细用法见[使用须知](https://rock-ttml.github.io/ttml-editor/notice.html)与 [Wiki](https://github.com/rock-ttml/ttml-editor/wiki)。

## 能做什么

<p align="center"><img alt="载入" src="assets/card-load-v2.svg" width="920"></p>
<p align="center"><img alt="处理" src="assets/card-process-v2.svg" width="920"></p>
<p align="center"><img alt="预览" src="assets/card-preview-v2.svg" width="920"></p>
<p align="center"><img alt="导出" src="assets/card-export-v2.svg" width="920"></p>

| 板块 | 做什么 |
| --- | --- |
| **载入** | 歌曲 / 歌词 / 粘贴集中一个入口；元数据、音质、Hi-Res、Dolby Atmos 真解析；内嵌 TTML 自动载入 |
| **处理** | 注音与翻译生成，进度绑定对应歌词行；简繁词级互转按词义选字（着 / 著、变 / 變、乐 / 樂） |
| **预览** | 歌词板多行并行逐字显示，注音在上、译文在下，背景歌词与声部动画一致 |
| **打轴** | 独立打轴页：逐字 / 逐行、多行跟随、每字上下时间、背景歌词进列、声部与段落、波形进度、起始 / 连续 / 结束、一键分词 |
| **逐行编辑** | 本行翻译、试听、时间微调、复制 / 删除 / 插入 / 合并 / 拆分、声部与背景、批量操作、撤销重做、单行简繁 |
| **导出** | 复制歌词 / 贡献歌词 / 导出歌词；格式菜单选 TTML 逐字 / 逐行、LRC，或嵌入 MP3 / FLAC / M4A |

### 注音

<p align="center"><img alt="注音" src="assets/card-roman-v2.svg" width="920"></p>

- 50 种语言，自动识别与手动选择一一对应，导出标签统一 `xx-Latn`，不串语言；吴语只保留一个「吴语」
- 本地词库与大模型互补：本地优先、大模型只补缺字；自动分词、逐段与原文时间对齐，光锥音乐里完整显示
- 日语只出日语罗马音；粤语出粤拼、默认不带声调数字；拉丁词混排不注音
- 方言单字读音来自汉字音典（MCPDict）字表，词库来源标在注音菜单与使用须知
- 歌名、艺人、作词作曲等开头信息不注音；外语信息可翻译，人名机构保留
- 背景歌词注音纳入生成、编辑、计数与导出；成分点击覆盖不清空，新数据校验成功才原子覆盖、失败保留旧版可撤销
- 注音只在点生成时添加，载入、切开关、导出不自动补；文件自带音译保留

### 翻译与大模型

<p align="center"><img alt="翻译" src="assets/card-translate-v2.svg" width="920"></p>

- **整行语义翻译**：整行理解后再译，不逐段拼贴；拉长重复先还原、混排外文融入整句、残留外文复检，拼贴不交付；背景歌词也翻（去整行外层括号、紧贴背景歌词下方），人名不丢，用词唯美保留歌词感
- **默认免费，也可接大模型**：不填 Key 用免费翻译；填 Key 可选 21 家现行模型 + 自定义接口，列表随各家最新模型更新、旧模型名自动迁移，官方 LOGO 随当前模型切换
- **本地优先、大模型补缺**：注音本地词库优先保准，大模型只补缺字不互相覆盖；翻译与注音都尽量省 tokens，长行不截断
- **配置加密记忆**：大模型配置 AES-GCM + IndexedDB 设备密钥加密存本机，Key 无明文落盘，刷新自动恢复、无需解锁密码；各站点各浏览器不共用，防串户
- **额度饼图**：设置里任何模型都有额度与 tokens 用量饼图，收起时也可见，显示具体模型与档位、高 / 低峰标识、剩余额度自动更新与预估费用；官方口径查不到不编总额度
- **Key 安全**：Key 只存本机浏览器，点显示才明文、隐藏回掩码，导出歌词不带 Key；歌词只发到你选的服务商，不经第三方服务器
- **失败重试**：单行失败不拖垮整首，成功行保留、失败行留旧版可单独重试；生成拆批重试与兜底，进度绑定对应歌词行不悬浮

### 打轴

- 独立打轴页，自动带入歌曲、元数据与任意歌词（TTML / LRC / QRC / KRC / YRC / SRT / ASS / VTT / 纯文本），不影响原有操作
- 逐字逐 span 与逐行两种模式；每字上绿 begin 下红 end，整行时间不显示；起始 / 连续 / 结束记点，播放中点字从该字续播、暂停只定位，前后 3 秒图标按钮
- 多行平滑跟随、手动划暂停跟随；背景歌词直接进打轴列可编辑可打背景轴；演唱者可增删重命名，段落自制菜单写入 TTML
- 字格长按底部抽屉：修改歌词六项、修改行七项（含插入本行上 / 下），全部可撤销；页内大模型注音翻译、一键分词
- 手机纯触摸、平板带键盘、电脑大屏双栏；键盘空格 / 退格 / 方向键等，提示按最近输入切换

### 逐行编辑与导出

- 逐行十项：本行翻译、试听本行、时间微调、复制 / 删除 / 插入 / 合并 / 拆分、声部与背景、批量操作、撤销重做、单行简繁、字数时长
- 底部三按钮：复制歌词 / 贡献歌词 / 导出歌词，格式自制菜单选 TTML 逐字 / 逐行、LRC 逐行，或嵌入 MP3 / FLAC / M4A 导出新歌曲文件（WAV / OGG 明说不支持直嵌）
- 导出概览为实际变化摘要；能自动修不拦导出，错语言仍拦

### 歌词仓库

<p align="center"><img alt="歌词仓库" src="assets/card-repo-v2.svg" width="920"></p>

登录 GitHub 后一键贡献到 [rock-ttml/ttml-lyrics](https://github.com/rock-ttml/ttml-lyrics)：设备码登录、自动查重、自动生成发行版，同名覆盖保留原歌名歌手与文件名，发行说明自动补最近修改时间与内容变动表；别人贡献走 fork 提 PR 自动审核合并。搜索歌词不用登录，在工具里搜歌名 / 歌手即可预览、下载，关键词简繁全半角不影响命中。

## 工作流

1. **载入**：歌曲字节先缓存，元数据与内嵌 TTML 从缓存读，换歌原子覆盖可撤销。
2. **注音**：逐段与正文 span 一一对齐生成，单行失败不拖垮整首，成功行保留、失败行可单独重试。
3. **翻译**：整行语义理解，残留外文复检，拼贴不交付。
4. **预览**：歌词板按声部左右排布，当前行高亮、上下行按距离模糊淡出。
5. **打轴 / 逐行编辑**：打轴页多行跟随、背景进列、字格长按菜单；逐行十项改单行，全部可撤销。
6. **导出 / 贡献**：导出概览是实际变化摘要；贡献自动查重，同名覆盖保留原歌名歌手与文件名。

> 隐私：歌词和歌曲只在本机浏览器处理、不上传。填大模型 Key 时歌词会发到你选的服务商；一键贡献会把歌词公开到歌词仓库。

## 技术栈

<p align="center">
  <img alt="HTML5" src="https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white">
  <img alt="CSS3" src="https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black">
  <img alt="PWA" src="https://img.shields.io/badge/PWA-5A0FC8?style=flat&logo=pwa&logoColor=white">
  <img alt="GitHub Pages" src="https://img.shields.io/badge/GitHub%20Pages-222222?style=flat&logo=githubpages&logoColor=white">
  <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat&logo=githubactions&logoColor=white">
  <img alt="Netlify" src="https://img.shields.io/badge/Netlify-00C7B7?style=flat&logo=netlify&logoColor=white">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white">
</p>

| 层 | 用什么 |
| --- | --- |
| 前端 | 原生 HTML / CSS / JavaScript，零框架、零构建，单文件 `index.html` 内联样式与脚本 |
| 音频 | Web Audio API 播放与波形，歌曲字节本地缓存，元数据 / 内嵌 TTML 本机解析 |
| 存储 | IndexedDB + Web Crypto（AES-GCM 设备密钥）加密保存大模型配置，Key 无明文落盘 |
| 离线 | PWA：`manifest.webmanifest` + `sw.js` Service Worker，可装机、离线打开 |
| 登录与贡献 | GitHub 设备码登录（OAuth），经 Netlify Functions 代理转发，一键贡献直写歌词仓库 |
| 自动化 | GitHub Actions：更新日志卡自动生成、发行版同步 Packages（容器镜像 + npm） |
| 脚本 | Python（`scripts/update_changelog.py` 生成 README 更新日志卡） |

## 架构

```text
index.html          单文件工具本体（UI + 注音/翻译/打轴/导出全部逻辑）
notice.html         使用须知独立页（用法、版权与词库来源、联系方式）
manifest.webmanifest / sw.js   PWA 装机与离线缓存
assets/             README 卡片、按钮与 LOGO（白卡红底 SVG）
scripts/            update_changelog.py：自动生成更新日志卡
.github/workflows/  更新日志、Packages 发布等自动化
```

- **纯前端、本地优先**：歌词与歌曲只在本机浏览器处理，不上传服务器；只有填大模型 Key 时歌词发到你选的服务商，一键贡献时歌词公开到歌词仓库。
- **注音逐段对齐**：注音拆到与每个正文 span 的 begin/end 一一对应，禁止跨段合并（光锥音乐等播放器只渲染逐段对齐的注音）；本地词库优先、大模型只补缺字。
- **歌词板隔离**：歌词板动画（弹簧滚动、逐字填充）与板外 UI 分开维护，改板外不碰歌词板。
- **版号单一来源**：`APP_VERSION` 常量渲染页脚，小步更新只推 Pages、不发版；发行版单文件下载、旧版保留。

## 本地开发

无构建步骤，克隆后直接打开即可：

```bash
git clone https://github.com/rock-ttml/ttml-editor.git
cd ttml-editor
python3 -m http.server 8000
# 浏览器打开 http://localhost:8000/
```

也可以直接双击 `index.html` 离线用（GitHub 登录与大模型等联网功能需走 http(s) 打开）。

改完自测：页面能进、按钮能点、载入一首歌走完注音 / 翻译 / 打轴 / 导出。提 PR 前看[贡献指南](CONTRIBUTING.md)：注音逐段对齐、歌词板隔离、不要改版号不要新建发行版，维护者统一发布。

## 部署与版本

| 入口 | 状态 |
| --- | --- |
| [GitHub Pages](https://rock-ttml.github.io/ttml-editor/) | 最新版，小步更新直接上页面 |
| EdgeOne | 暂时是旧版，同步后两个入口为同一份工具 |
| [发行版](https://github.com/rock-ttml/ttml-editor/releases/latest) | v3.0.8 单文件下载，旧版保留 |
| [使用须知](https://rock-ttml.github.io/ttml-editor/notice.html) | 用法、打轴说明、版权与词库来源、联系方式 |
| [歌词仓库](https://github.com/rock-ttml/ttml-lyrics) | 一键贡献与免登录搜索 |
| [Wiki](https://github.com/rock-ttml/ttml-editor/wiki) | 快速开始、注音翻译、打轴、贡献、常见问题 |
| Packages | 容器镜像与 npm 包随发行版自动同步 |

## 更新日志

<!-- changelog:start -->
<p align="center"><img alt="更新日志：v3.0.8 之后未发版的更新" src="assets/changelog.svg?v=f8575b89" width="920"></p>
<!-- changelog:end -->

## 鸣谢

| 参考 / 使用 | 用在哪 |
| --- | --- |
| [LunaBeat](https://github.com/2755337087/LunaBeat) | 打轴页面参考：每字上下时间、长按抽屉、演唱者与段落 |
| [amll-ttml-tool](https://github.com/amll-dev/amll-ttml-tool) / [editor.amll.dev](https://editor.amll.dev/) | 打轴大屏逻辑参考：字格时间胶囊、行号左栏、波形进度 |
| [applemusic-like-lyrics](https://github.com/amll-dev/applemusic-like-lyrics) / [amll-hub](https://github.com/amll-dev/amll-hub) | 歌词板动画与仓库说明结构参考 |
| [汉字音典 MCPDict](https://github.com/osfans/MCPDict)（MIT） | 方言单字读音字表内嵌 |
| 小学堂吴语资料库（PDM） | 吴语词库补字，免费公开资料 |

词库来源与授权细节见使用须知版权节。

## 联系

<p align="center">
  <a href="mailto:rockdev2003@gmail.com"><img alt="邮箱" src="assets/buttons/email-v3.svg" height="36"></a>
  <a href="https://weibo.com/u/3649199135"><img alt="微博" src="assets/buttons/weibo-v3.svg" height="36"></a>
  <a href="https://163cn.tv/bmP5ABNm"><img alt="网易云" src="assets/buttons/netease-v3.svg" height="36"></a>
  <a href="https://v.douyin.com/sky3pD3m8B4/"><img alt="抖音" src="assets/buttons/douyin-v3.svg" height="36"></a>
  <a href="https://x.com/TheRock_Dev"><img alt="X" src="assets/buttons/x-v3.svg" height="36"></a>
  <a href="https://t.me/ttmlxiugai"><img alt="Telegram" src="assets/buttons/telegram-v3.svg" height="36"></a>
</p>

## 支持与反馈

- 先看[使用须知](https://rock-ttml.github.io/ttml-editor/notice.html)与 [Wiki 常见问题](https://github.com/rock-ttml/ttml-editor/wiki)；刷新后仍是旧版，先清浏览器缓存再试。
- Bug 与功能建议走 [Issue 模板](https://github.com/rock-ttml/ttml-editor/issues/new/choose)，带版本、设备 / 浏览器、复现步骤与样本。
- 安全问题不要公开开 Issue，见 [SECURITY.md](SECURITY.md)；其余支持渠道见 [SUPPORT.md](SUPPORT.md)。
- 引用本项目可用仓库页的「Cite this repository」（[CITATION.cff](CITATION.cff)）。

## 开源与贡献

本项目以 [AGPL-3.0](LICENSE) 许可证开源：改了对外提供服务，须公开源码。

- 贡献代码：[贡献指南](CONTRIBUTING.md) · [行为准则](CODE_OF_CONDUCT.md)
- 报告问题：[Issue](https://github.com/rock-ttml/ttml-editor/issues/new/choose) · 安全问题见 [SECURITY.md](SECURITY.md)
- 更新记录：[CHANGELOG.md](CHANGELOG.md) · [发行版](https://github.com/rock-ttml/ttml-editor/releases)
- 歌词贡献不用写代码：工具里登录 GitHub 一键贡献即可；代码贡献先看贡献指南，注音逐段对齐、歌词板隔离等硬规格不要改坏

<sub>运营者 Rock</sub>
