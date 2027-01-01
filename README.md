<p align="center">
  <a href="https://rock-ttml.github.io/ttml-editor/"><img alt="TTML Editor" src="assets/logo-rounded.svg?v=2" width="128"></a>
</p>

<h1 align="center">TTML Editor</h1>

<p align="center"><strong>TTML 修改</strong> — 逐字歌词编辑工具<br>注音 · 翻译 · 打轴 · 分享图 · 一键贡献</p>

<p align="center">
  <a href="https://rock-ttml.github.io/ttml-editor/"><img src="assets/nav-online.svg" alt="在线使用" height="30"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/releases/tag/v4.0.0B"><img src="assets/nav-download.svg" alt="下载 v4.0.0B 预览版" height="30"></a>
  <a href="https://github.com/rock-ttml/ttml-lyrics"><img src="assets/nav-lyrics.svg" alt="歌词库" height="30"></a>
  <a href="https://github.com/rock-ttml/ttml-lexicon"><img src="assets/nav-lexicon.svg" alt="AI 词库" height="30"></a>
  <a href="https://modelscope.cn/studios/rockdev2003/ttml-editor"><img src="assets/nav-mirror.svg" alt="大陆镜像" height="30"></a>
  <a href="https://ttml-editor-e07.pages.dev"><img src="assets/nav-cloudflare.svg" alt="Cloudflare 海外入口" title="Cloudflare 海外入口，大陆直连不保证" height="30"></a>
  <a href="https://rock-ttml.github.io/ttml-editor/notice.html"><img src="assets/nav-notice.svg" alt="使用须知" height="30"></a>
  <a href="https://github.com/rock-ttml/ttml-editor/wiki"><img src="assets/nav-wiki.svg" alt="Wiki" height="30"></a>
</p>

| 产品 | TTML Editor（TTML 修改） |
| --- | --- |
| 最新正式版 | v4.0.0 |
| 预览版 | [v4.0.0B 预览版](https://github.com/rock-ttml/ttml-editor/releases/tag/v4.0.0B)（Pages 同步此版） |
| 发布者 | [rock-ttml](https://github.com/rock-ttml) |
| 许可证 | [AGPL-3.0](LICENSE) |
| 运行平台 | 手机 / 平板 / 电脑浏览器，PWA 可装机离线用 |
| 在线使用 | [rock-ttml.github.io/ttml-editor](https://rock-ttml.github.io/ttml-editor/) |


<p align="center">
  <a href="https://github.com/rock-ttml/ttml-editor/releases/latest"><img alt="最新发行版" src="https://img.shields.io/github/v/release/rock-ttml/ttml-editor?style=flat&label=%E7%89%88%E6%9C%AC&color=fa2c55&labelColor=1c1c24"></a>
  <a href="LICENSE"><img alt="许可证 AGPL-3.0" src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-AGPL--3.0-fa2c55?style=flat&labelColor=1c1c24"></a>
  <a href="https://github.com/rock-ttml/ttml-editor"><img alt="Stars" src="https://img.shields.io/github/stars/rock-ttml/ttml-editor?style=flat&label=Stars&color=fa2c55&labelColor=1c1c24"></a>
</p>

<p align="center"><sub>发布渠道：GitHub Pages（最新版）· <a href="https://modelscope.cn/studios/rockdev2003/ttml-editor">大陆镜像（魔搭）</a> · <a href="https://modelscope.cn/studios/rockdev2003/ttml-lexicon">词库大陆镜像（魔搭）</a> · <a href="https://ttml-editor-e07.pages.dev">Cloudflare 入口</a> · <a href="https://ttml-lexicon.pages.dev">词库 Cloudflare 入口</a>（海外入口，大陆直连不保证）· EdgeOne 镜像（海外入口，大陆需 VPN）· GitHub Releases（单文件下载）</sub></p>

浏览器打开就能用：载入歌曲或歌词，注音、翻译、打轴都在本机完成，导出或一键贡献。单文件，免安装。

```xml
<!-- 逐字 TTML：每个 span 一段，注音与原文 begin/end 一一对齐 -->
<p begin="00:12.340" end="00:15.120" ttm:agent="v1">
  <span begin="00:12.340" end="00:12.820">忘</span>
  <span begin="00:12.820" end="00:13.260">れ</span>
  <span begin="00:13.260" end="00:13.700">た</span>
  <span ttm:role="x-roman" xml:lang="ja-Latn">wa su re ta</span>
  <span ttm:role="x-translation" xml:lang="zh">遗忘的</span>
</p>
```

```js
// 零框架单文件：载入 → 注音/翻译 → 打轴 → 导出，全在本机
const APP_VERSION = "v4.0.0B 预览版"; // 版号单一常量
loadSong(file);              // 元数据 + 内嵌 TTML 自动载入
await generateRomanization(); // 本地优先，大模型只补缺字
await generateTranslation();  // 整行语义，残留外文复检
exportTTML();                 // 逐 span 对齐导出 / 一键贡献
```


## 下载与安装

| 方式 | 说明 |
| --- | --- |
| [在线使用](https://rock-ttml.github.io/ttml-editor/) | 浏览器直接打开，无需安装，始终为最新版 |
| [下载 v4.0.0B 预览版](https://github.com/rock-ttml/ttml-editor/releases/tag/v4.0.0B) | 单文件 HTML，含注音自动补齐、12 月模型、分享小选项 |
| [下载正式版 v4.0.0](https://github.com/rock-ttml/ttml-editor/releases/latest) | 稳定版单文件，旧版本在[发行版列表](https://github.com/rock-ttml/ttml-editor/releases)保留 |
| [PWA 装机](https://rock-ttml.github.io/ttml-editor/) | 在线版浏览器菜单「添加到主屏幕 / 安装应用」，装机后可离线打开 |

> 发行版附件命名：今后为 `TTML-Editor-v版本号.html`（预览版加 `-preview`）；旧版附件 `TTML-XiuGai-*` 保留原名不改。

## 系统要求

- 现代浏览器：Chrome / Edge / Safari / Firefox 近期版本（手机、平板、电脑均可）
- 在线使用、GitHub 登录一键贡献、大模型翻译 / 注音需要联网；单文件离线版的载入、注音（本地词库）、打轴、导出无需联网
- 无需安装运行时：零框架、零构建，单文件运行；大模型功能需自备各服务商 API Key（默认免费翻译不填 Key 也可用）

## 目录

- [下载与安装](#下载与安装) · [系统要求](#系统要求) · [快速开始](#快速开始) · [能做什么](#能做什么)
- [工作流](#工作流) · [技术栈](#技术栈) · [架构](#架构) · [代码原理与操作逻辑](#代码原理与操作逻辑)
- [本地开发](#本地开发) · [部署与版本](#部署与版本) · [更新日志](#更新日志)
- [鸣谢](#鸣谢) · [支持渠道](#支持渠道) · [开源与贡献](#开源与贡献)

## 快速开始

1. 打开[在线使用](https://rock-ttml.github.io/ttml-editor/)；中国大陆免 VPN 可走[大陆镜像（魔搭）](https://modelscope.cn/studios/rockdev2003/ttml-editor)（词库页镜像：[魔搭词库](https://modelscope.cn/studios/rockdev2003/ttml-lexicon)），海外可走 [Cloudflare 入口](https://ttml-editor-e07.pages.dev)（词库页 [Cloudflare 入口](https://ttml-lexicon.pages.dev)，大陆直连不保证）或 [EdgeOne 镜像](https://developed-fuchsia-a8puvuns.edgeone.dev/)（大陆需 VPN），各入口是同一份工具；或从[发行版](https://github.com/rock-ttml/ttml-editor/releases/latest)下载单文件离线用。
2. 载入歌曲文件或歌词文件，也可以直接粘贴歌词。歌曲的元数据与内嵌 TTML 会自动识别载入；LRC / QRC / KRC / YRC / SRT / ASS / VTT 按内容识别转 TTML。
3. 在处理区生成注音或翻译，或点「开始打轴」逐字 / 逐行对时间轴；逐行编辑里改单行。
4. 在歌词板预览逐字效果，确认后复制、导出，或登录 GitHub 一键贡献。搜索歌词不用登录。

手机、平板、电脑都能用，界面繁體可切换（歌词不跟随）。详细用法见[使用须知](https://rock-ttml.github.io/ttml-editor/notice.html)与 [Wiki](https://github.com/rock-ttml/ttml-editor/wiki)。

## 能做什么


| 板块 | 做什么 |
| --- | --- |
| **载入** | 歌曲 / 歌词 / 粘贴一个入口；元数据与内嵌 TTML 自动载入 |
| **处理** | 注音、翻译、简繁；进度绑定对应歌词行 |
| **预览** | 歌词板多行逐字，注音在上、译文在下 |
| **打轴** | 逐字 / 逐行、多行跟随、背景进列、一键分词 |
| **逐行编辑** | 翻译、试听、微调、复制删除插入合并拆分、批量、撤销 |
| **分享图** | 自选最多 10 行、10 种风格、折叠小选项调清晰度 |
| **导出** | TTML / LRC，或嵌入 MP3 / FLAC / M4A |

### 注音


- 多种语言，自动识别与手动选择一一对应，导出标签统一 `xx-Latn`，不串语言；吴语只保留一个「吴语」
- 本地词库与大模型互补：本地优先、大模型只补缺字；自动分词、逐段与原文时间对齐，光锥音乐里完整显示
- 日语只出日语罗马音；粤语出粤拼、默认不带声调数字；拉丁词混排不注音
- 方言单字读音来自汉字音典（MCPDict）字表，词库来源标在注音菜单与使用须知
- 歌名、艺人、作词作曲等开头信息不注音；外语信息可翻译，人名机构保留
- 背景歌词注音纳入生成、编辑、计数与导出；成分点击覆盖不清空，新数据校验成功才原子覆盖、失败保留旧版可撤销
- 注音只在点生成时添加，载入、切开关、导出不自动补；文件自带音译保留

### 翻译与大模型


- **整行语义翻译**：整行理解后再译，不逐段拼贴；拉长重复先还原、混排外文融入整句、残留外文复检，拼贴不交付；背景歌词也翻（去整行外层括号、紧贴背景歌词下方），人名不丢，用词唯美保留歌词感
- **默认免费，也可接大模型**：不填 Key 用免费翻译；填 Key 可选 21 家现行模型 + 自定义接口，列表随各家最新模型更新、旧模型名自动迁移，官方 LOGO 随当前模型切换
- **本地优先、大模型补缺**：注音本地词库优先保准，大模型只补缺字不互相覆盖；翻译与注音都尽量省 tokens，长行不截断
- **配置加密记忆**：大模型配置 AES-GCM + IndexedDB 设备密钥加密存本机，Key 无明文落盘，刷新自动恢复、无需解锁密码；各站点各浏览器不共用，防串户
- **额度饼图**：设置里任何模型都有额度与 tokens 用量饼图，收起时也可见，显示具体模型与档位、高 / 低峰标识、剩余额度自动更新与预估费用；官方口径查不到不编总额度
- **Key 安全**：Key 只存本机浏览器，点显示才明文、隐藏回掩码，导出歌词不带 Key；歌词只发到你选的服务商，不经第三方服务器
- **失败重试**：单行失败不拖垮整首，成功行保留、失败行留旧版可单独重试；生成拆批重试与兜底，进度绑定对应歌词行不悬浮

### 打轴

- 独立打轴页，自动带入歌曲、元数据与任意歌词（TTML / LRC / QRC / KRC / YRC / SRT / ASS / VTT / 纯文本），不影响原有操作
- 逐字逐 span 与逐行两种模式；每字上方 begin、下方 end（统一灰字），整行时间不显示；单点选中当前词、双击从该词播放，播放中单点只选中不续播；起始 / 连续 / 结束与 F / G / H 按选中词记点（见「代码原理与操作逻辑」），前后 3 秒图标按钮
- 多行平滑跟随、手动划暂停跟随；背景歌词直接进打轴列可编辑可打背景轴；演唱者可增删重命名，段落自制菜单写入 TTML
- 字格长按底部抽屉：修改歌词六项、修改行七项（含插入本行上 / 下），全部可撤销；页内大模型注音翻译、一键分词
- 手机纯触摸、平板带键盘、电脑大屏双栏；键盘空格 / 退格 / 方向键等，提示按最近输入切换

### 逐行编辑与导出

- 逐行十项：本行翻译、试听本行、时间微调、复制 / 删除 / 插入 / 合并 / 拆分、声部与背景、批量操作、撤销重做、单行简繁、字数时长
- 底部三按钮：复制歌词 / 贡献歌词 / 导出歌词，格式自制菜单选 TTML 逐字 / 逐行、LRC 逐行，或嵌入 MP3 / FLAC / M4A 导出新歌曲文件（WAV / OGG 明说不支持直嵌）
- 导出概览为实际变化摘要；能自动修不拦导出，错语言仍拦

### 歌词仓库


登录 GitHub 后一键贡献到 [rock-ttml/ttml-lyrics](https://github.com/rock-ttml/ttml-lyrics)：设备码登录、自动查重、自动生成发行版，同名覆盖保留原歌名歌手与文件名，发行说明自动补最近修改时间与内容变动表；贡献走 fork 提 PR 人工审核，工具页显示「已提交审核」；人工审批通过合并后，工作流自动填写发行说明最近修改时间与内容变动表。搜索歌词不用登录，在工具里搜歌名 / 歌手即可预览、下载，关键词简繁全半角不影响命中。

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
  <a href="https://developer.mozilla.org/zh-CN/docs/Web/HTML"><img alt="HTML5" src="https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white"></a>
  <a href="https://developer.mozilla.org/zh-CN/docs/Web/CSS"><img alt="CSS3" src="https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white"></a>
  <a href="https://developer.mozilla.org/zh-CN/docs/Web/JavaScript"><img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black"></a>
  <a href="https://web.dev/progressive-web-apps/"><img alt="PWA" src="https://img.shields.io/badge/PWA-5A0FC8?style=flat&logo=pwa&logoColor=white"></a>
  <a href="https://pages.github.com/"><img alt="GitHub Pages" src="https://img.shields.io/badge/GitHub%20Pages-222222?style=flat&logo=githubpages&logoColor=white"></a>
  <a href="https://docs.github.com/actions"><img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat&logo=githubactions&logoColor=white"></a>
  <a href="https://www.netlify.com/"><img alt="Netlify" src="https://img.shields.io/badge/Netlify-00C7B7?style=flat&logo=netlify&logoColor=white"></a>
  <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white"></a>
</p>

| 层 | 用什么 |
| --- | --- |
| 前端 | 原生 HTML / CSS / JavaScript，零框架、零构建，单文件 `index.html` 内联样式与脚本 |
| 音频 | `<audio>` 播放，Web Audio（OfflineAudioContext）解码绘制波形，歌曲字节本地缓存，元数据 / 内嵌 TTML 本机解析 |
| 存储 | IndexedDB 存不可导出设备密钥，Web Crypto AES-GCM 加密大模型配置、密文存 localStorage，Key 无明文落盘 |
| 离线 | PWA：`manifest.webmanifest` + `sw.js` Service Worker，可装机、离线打开 |
| 登录与贡献 | GitHub 设备码登录（OAuth），经 Netlify Functions 代理转发，一键贡献自动 fork 提 PR、人工审核合并 |
| 自动化 | GitHub Actions：更新日志自动生成、歌词仓库同步、发行版同步 Packages（容器镜像 + npm） |
| 脚本 | Python（`scripts/update_changelog.py` 生成 README 纯文字更新日志列表） |

## 架构

```text
index.html          单文件工具本体（UI + 注音/翻译/打轴/导出全部逻辑）
notice.html         使用须知独立页（用法、版权与词库来源、联系方式）
preview.html        旧预览页跳转（保留兼容旧链接）
manifest / sw.js    PWA 装机与离线缓存
assets/             LOGO 与联系按钮（旧版 SVG 卡片已停用，待清理）
lyrics/             歌词仓库同步副本（工作流自动同步，勿手改）
scripts/            update_changelog.py：自动生成更新日志列表
.github/            工作流、Issue/PR 模板与 Dependabot
Dockerfile          容器镜像与 npm 包发布
README / LICENSE    项目说明与社区文件
```

- **纯前端、本地优先**：歌词与歌曲只在本机浏览器处理，不上传服务器；只有填大模型 Key 时歌词发到你选的服务商，一键贡献时歌词公开到歌词仓库。
- **注音逐段对齐**：注音拆到与每个正文 span 的 begin/end 一一对应，禁止跨段合并（光锥音乐等播放器只渲染逐段对齐的注音）；本地词库优先、大模型只补缺字。
- **歌词板隔离**：歌词板动画（弹簧滚动、逐字填充）与板外 UI 分开维护，改板外不碰歌词板。
- **版号单一来源**：`APP_VERSION` 常量渲染页脚，小步更新只推 Pages、不发版；发行版单文件下载、旧版保留。

## 代码原理与操作逻辑

<details>
<summary><strong>点这里展开：数据流、注音、翻译、打轴、歌词板、分享图、贡献与导出原理</strong></summary>

这一节把「点了按钮之后代码里发生了什么」写透。工具本体是单个 `index.html`（原生 HTML / CSS / JavaScript，零框架、零构建），样式与脚本全部内联；`notice.html` 是使用须知，`sw.js` + `manifest.webmanifest` 提供 PWA 离线，登录代理在独立仓库经 Netlify Functions 转发。

### 总数据流

```text
载入（歌曲 / 歌词文件 / 粘贴 / 搜索载入）
  → 按内容识别格式 → 解析成统一的歌词文档（行 + 逐字 span + 时间）
  → 处理（注音 / 翻译 / 简繁 / 逐行编辑 / 打轴）只改文档，不改原文件
  → 歌词板按文档实时预览（播放进度驱动高亮与滚动）
  → 导出（TTML / LRC / 嵌入音频）或一键贡献（fork 提 PR，人工审核）
```

所有处理都在本机浏览器完成。例外只有三处联网：填了大模型 Key 时歌词发到你选的服务商；GitHub 登录与一键贡献走 GitHub 接口；搜索歌词读歌词仓库的公开清单。

### 数据模型：一切围绕逐字 span

- TTML 用浏览器原生 `DOMParser` 解析成 XML 文档，代码按本地名（localName）找元素，不依赖命名空间前缀写法。
- 每行歌词拆成一个个带 `begin` / `end` 的逐字 span；主歌词、背景歌词、注音、翻译、声部（V1 / V2 / 合唱）与段落各自有角色判定，互不串位。
- 注音必须拆到与每个正文 span 的 begin/end 一一对齐，禁止跨段合并——光锥音乐等播放器只渲染逐段对齐的注音，跨段合并会被整段丢弃。载入时发现分段不一致会静默自动拆分，不弹提示。
- 歌名、艺人、作词作曲等开头元数据区只认文档开头判定：这些行不注音（外语可翻译、人名机构保留），正文里出现同名行仍正常注音。

### 载入与格式识别

- 格式按内容识别，不看扩展名：TTML / LRC / QRC / KRC / YRC / SRT / ASS / VTT / 纯文本统一转成同一套行 + span 模型再编辑。
- 载入歌曲时先把音频字节缓存下来，元数据（歌名、歌手、封面、音质 / Hi-Res / Dolby Atmos）和内嵌 TTML 都从缓存字节在本机解析，避免浏览器回收文件句柄后读不到（NotReadableError）。
- 换歌是原子覆盖：新数据校验成功才替换旧现场，失败保留旧版；覆盖可撤销。刷新页面不自动恢复现场，手动点「最近编辑」才恢复。

### 注音：语言判定 → 本地词库 → 大模型补缺 → 对齐校验

1. **判语言**：按文字特征给每行打分（假名、谚文、粤语特征字、方言特征字、拉丁语种等），自动识别集合与手动菜单一一对应；特征不足时提示手选，不默认普通话。手选为准，识别 = 生成 = 导出标签（统一 `xx-Latn`）严格绑定，冲突标记失败、不串语言兜底。
2. **本地优先**：方言单字读音来自内嵌的汉字音典（MCPDict）字表，吴语另有免费词库补字；本地能注的先注，保证准确且离线可用。
3. **大模型只补缺**：本地缺字才发给大模型补，词段去重、限制输出长度省 tokens；日语只出日语罗马音、粤语出粤拼默认不带声调数字、英语等拉丁词混排不注音。
4. **对齐与容错**：生成结果自动分词、逐词拆回每个 span 对齐；单行失败不拖垮整首，成功行保留、失败行留旧注音可单独重试。进度条绑定对应歌词行，不悬浮。

### 翻译：整行语义，不是拼贴

- 整行理解后再译：拉长重复先还原、混排外文融入整句、人名不丢；译后做残留外文复检，中文加原文的拼贴结果不交付。
- 不填 Key 走默认免费翻译；填 Key 可选 21 家现行模型 + 自定义接口。生成拆批并发、失败重试与兜底，单行失败保留旧译文可单独重试。
- 背景歌词译文去掉整行外层括号、紧贴背景歌词下方；双排翻译按语言去重。

### 打轴：选中词就是记点对象

- **点选逻辑**：单点字格只选中当前词（游标移动，不动播放头；播放中单点也不续播），双击才从该词 begin 播放。手动选中后播放跟随不再抢游标，点同步播放 / 从头 / 前后 3 秒等才恢复跟随。选中框层级最高，永远看得清当前词。
- **记点语义**（参考 amll-editor）：F / 起始只记选中词开始、不推进；G / 连续记选中词结束 + 下一词开始并推进（选中词还没开始时先记它开始）；H / 结束记选中词结束并推进到下一词。句末记点自动跳下一行，逐行与背景歌词同口径。
- **延迟补偿**：播放中记点时间 = 播放进度 − 延迟补偿 × 倍速，默认 100ms，可切 0–300ms 并记住；暂停记点不扣。波形由 Web Audio（`OfflineAudioContext` + `decodeAudioData`）离线解码绘制，播放本身用 `<audio>`。
- **错误警示**：结束不晚于开始、与上一字重叠、开始早于上一字，任一命中即红虚线框 + 行头红标签，点标签跳到第一个错误字；只警示，不拦导出与贡献。已打轴行有绿 / 黄小标签（整行完成 / 已打 x/y）。
- **同步回主页**：打轴结果实时同步回主页歌词板与编辑区，关闭打轴页强制同步；返回未修改会提示「未修改」。播放跟随用舒适区滚动：播放行在列表 12%–55% 内不滚动，离开才一次平滑到位，不上下弹。

### 歌词板：弹簧滚动与板外隔离

- 当前行定位用临界阻尼弹簧（anchor 0.35、omega 8.6，点行 11.5），非线性单调、不回弹；旧滚动逻辑不与弹簧双写 `scrollTop`。用户手动滑动后冷却 4.2 秒再恢复自动跟随。
- 多行并行逐字显示，当前行高亮放大、上下行按距离模糊淡出（大屏去掉邻行模糊提亮）；V1 靠左、V2 靠右、合唱靠左与 V1 同侧，无声部行居中；注音在上、译文在下，长音高亮、长拖音柔光，背景歌词到点才展开。
- 歌词板与板外 UI 代码隔离：改板外样式不碰歌词板。

### 分享图：先选歌词，再选风格

1. 点歌词板分享按钮，先弹出自选歌词菜单（自制毛玻璃底部菜单，不用系统弹窗）：默认选中当前行附近 5 行，可逐行点选 / 取消，也可一键「当前行附近 5 行 / 只选当前行 / 清空」，最多选 10 行，6–10 行自动长图上下渐隐；当前行有标记，列表自动滚到当前行。
2. 点「下一步 · 选风格」才弹出风格菜单：10 种风格可选——沉浸毛玻璃、清晰海报、封面大图、纯黑极简、浅色纸感、居中歌词、霓虹光晕、Apple Music 风（大封面居中 + 标题歌手居中 + 歌词大字）、Spotify 风（深绿黑底 + 绿色点缀）、长图。每种风格各自配好比例（4:5 / 3:4 / 1:1 / 9:16 / 1:2 长图），菜单里标明比例，点风格即时预览（半倍渲染），上一步可回去改选歌词；选过的风格会记住。
3. 选风格菜单里有折叠「小选项」：上下渐隐模糊可开关、非当前行清晰 / 轻微 / 标准、清晰增强开关，选项会记住。
4. 点「生成图片」按所选风格全尺寸渲染 PNG 下载（宽 2160，高度按比例），只生成歌词板图，不截整页。注音小字在主歌词上方逐词对齐，译文在下，背景歌词与人名一并带上；沉浸毛玻璃上下行按距离遮罩模糊淡出，清晰类风格全行清晰。
5. 版式对齐不错位：封面、标题、歌手、歌词、页脚按风格版式对齐（居中版式封面标题居中、左排版式封面左标题右），logo 看版式加（居中版式页脚居中，其余左下，Spotify / Apple Music 风带对应色描边），右下角不写风格名、无左侧竖线。
6. 不乱截断：歌名、歌手、专辑、译文完整显示不加省略号；文字太长按比例缩小（标题自动缩字号、长歌手缩字号、所选歌词总量越长整体字号越小），靠换行与缩放适配，不丢字。

### 配置与密钥：加密存本机

- 大模型配置用 Web Crypto AES-GCM 加密，设备密钥是 IndexedDB 里不可导出的密钥，密文存 localStorage；Key 无明文落盘，刷新自动恢复、无需解锁密码，各站点各浏览器不共用。
- Key 点显示才明文、隐藏回掩码；导出歌词不带 Key。额度饼图按各服务商官方口径显示，查不到不编总额度。

### 搜索、预览、下载：未登录也能用

- 搜索免登录。未登录时 GitHub 公开接口按 IP 限流（每小时 60 次），列目录失败会自动切换备用曲库清单（歌词仓库 README 曲库表 → jsDelivr 目录 → 本地缓存清单），预览与载入走 raw 直链不耗额度。
- 搜索后自动打开最佳匹配的歌词板预览；链接带 `?preview=` 直达预览，带 `?download=` 打开工具页自动按完整原名「歌名 - 歌手.ttml」下载（浏览器拦截无手势下载时，点列表「下载文件」即可）。歌单每行只有一个「下载文件」按钮。

### 一键贡献：自动 fork + 人工审核

1. 登录走 GitHub 设备码（OAuth App，scope `public_repo`），浏览器不能直连的换码步骤经 Netlify Functions 代理转发；登录倒计时只在点头像的环形小卡里，剩 5 分钟自动续期。
2. 点贡献先查重：核心歌名剥掉「[分轨]」「（内嵌TTML）」等杂项括号（(Live) 等版本后缀保留），歌名 + 歌手都对上才算同歌；同名走覆盖，保留原歌名歌手与文件名。
3. 所有人（含仓库主本人）一视同仁：工具自动 fork 歌词仓库（网友不用手动 fork，按上游 forks 列表匹配自己的 fork）、建分支、提交「歌名 - 歌手.ttml」、提 PR，工具页显示「已提交审核」。
4. 维护者点「审批」批准后，工作流自动合并（重名不阻断、覆盖合并），再自动发 / 更新发行版，发行说明自动填最近修改时间与内容变动表，并评论 @投稿人致谢（触发 GitHub 通知邮件；对方关掉邮件通知则收不到）。

### 导出与嵌入

- 导出前给「变化内容」实际摘要；能自动修的问题不拦导出，注音错语言仍拦。
- 格式可选 TTML 逐字 / 逐行、LRC 逐行；嵌入导出把歌词写进 MP3 / FLAC / M4A 生成新歌曲文件，原音频不重编码，WAV / OGG 不支持直嵌会明说。

### 操作逻辑速查

| 你做什么 | 系统做什么 | 结果 / 兜底 |
| --- | --- | --- |
| 载入歌曲 | 缓存字节、解析元数据与内嵌 TTML | 自动载入歌词，覆盖可撤销 |
| 点生成注音 / 翻译 | 判语言 → 本地词库 → 大模型补缺 → 对齐校验 | 进度绑行；单行失败留旧版可重试 |
| 点成分覆盖 | 新数据校验成功才原子替换 | 失败保留旧版，可撤销；不用先清空 |
| 单点 / 双击打轴字格 | 单点选中、双击从该词播放 | 播放中单点不续播，游标不被跟随抢 |
| 按 F / G / H | 按选中词记开始 / 连续 / 结束 | 句末自动跳下一行，错误红框警示 |
| 搜索歌词 | 免登录查曲库，限流切备用清单 | 自动打开最佳匹配预览 |
| 点下载文件 | 按完整原名保存 TTML | 只有一个下载按钮，不出安全名 |
| 点一键贡献 | 查重 → 自动 fork → 提 PR | 显示「已提交审核」，等人工批准 |
| 导出 | 变化摘要 → 选格式 / 嵌入音频 | 错语言拦导出，其余自动修 |

</details>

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
| [大陆镜像（魔搭）](https://modelscope.cn/studios/rockdev2003/ttml-editor) | 中国大陆免 VPN 入口（ModelScope 创空间 Static 免费托管）；手动上传版，可能晚于 Pages，同步需手动更新或工作流推送 |
| [词库大陆镜像（魔搭）](https://modelscope.cn/studios/rockdev2003/ttml-lexicon) | 词库展示页大陆入口，同为手动上传版 |
| [Cloudflare 入口](https://ttml-editor-e07.pages.dev) | 海外入口（大陆直连不保证），关联 GitHub 仓库自动部署，与 GitHub Pages 是同一份工具 |
| [词库 Cloudflare 入口](https://ttml-lexicon.pages.dev) | 词库展示页海外入口（大陆直连不保证），自动部署 |
| [EdgeOne 镜像](https://developed-fuchsia-a8puvuns.edgeone.dev/) | 海外入口（大陆需 VPN），与 GitHub Pages 是同一份工具 |
| [v4.0.0B 预览版](https://github.com/rock-ttml/ttml-editor/releases/tag/v4.0.0B) | 预览单文件下载，Pages 同步此版 |
| [正式版 v4.0.0](https://github.com/rock-ttml/ttml-editor/releases/latest) | 稳定单文件下载，旧版保留 |
| [Packages](https://github.com/orgs/rock-ttml/packages) | 容器镜像 `ghcr.io/rock-ttml/ttml-editor` 与 npm 包 `@rock-ttml/ttml-editor` 随发行版自动同步；旧包 `@zjbenjamin/ttml-xiu-gai` 与旧镜像已停更保留 |

## 更新日志

<!-- changelog:start -->
v4.0.0B 之后未发版的工具更新（27 项）：

- `2027-01-01 12:26` 歌曲元数据补全：贡献预览卡完整字段与封面、音频内嵌字段扩展
- `2027-01-01 12:20` 修复 Recording Engineer 等复合 credits 标签翻译失败：本地直译标签、人名机构保留，不送大模型不被残留校验拦
- `2027-01-01 12:17` 一键贡献歌曲卡片预览+发行说明卡片替代表格,标签按元数据打(song-card-20270101)
- `2026-12-31 00:42` fix: A/Z单字母与品牌保留不误拦翻译,注音已对齐不拦导出,词库按当前语言拉取本地命中
- `2026-12-30 19:55` feat: GitHub 登录代理切 Cloudflare Worker 优先，Netlify 兜底
- `2026-12-30 13:06` docs(notice): 使用须知加 AI 词库入口
- `2026-12-30 11:00` 打轴页顺滑优化：跟随提频与增量渲染
- `2026-12-30 06:36` feat: 注音纠错规则写入大模型提示词(俄语变体/闽南词级/日语防拼音/各语言转写表)
- `2026-12-30 06:35` fix: 日语故に/絞め合う/患者词典与 wo/ka nja 纠正
- `2026-12-30 06:29` fix: 闽南语词级注音补常见词,需�� su iàu 纠正要/爱混读
- `2026-12-30 06:27` fix: 俄语及各语言注音转写校验放宽变体,本地转写不再被拼音拦截误杀
- `2026-12-30 03:11` fix(tap): 背景歌词按钮把选中行转上一行背景,只保留一个按钮
- 还有 15 项，见提交记录。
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

## 支持渠道

<p align="center">
  <a href="mailto:rockdev2003@gmail.com"><img alt="邮箱" src="assets/buttons/email-v3.svg" height="44"></a>
  <a href="https://weibo.com/u/3649199135"><img alt="微博" src="assets/buttons/weibo-v3.svg" height="44"></a>
  <a href="https://163cn.tv/bmP5ABNm"><img alt="网易云" src="assets/buttons/netease-v3.svg" height="44"></a>
  <a href="https://v.douyin.com/sky3pD3m8B4/"><img alt="抖音" src="assets/buttons/douyin-v3.svg" height="44"></a>
  <a href="https://x.com/TheRock_Dev"><img alt="X" src="assets/buttons/x-v3.svg" height="44"></a>
  <a href="https://t.me/ttmlxiugai"><img alt="Telegram" src="assets/buttons/telegram-v3.svg" height="44"></a>
</p>

| 渠道 | 用途 |
| --- | --- |
| [使用须知](https://rock-ttml.github.io/ttml-editor/notice.html) / [Wiki](https://github.com/rock-ttml/ttml-editor/wiki) | 用法说明、打轴教程、常见问题 |
| [GitHub Issue](https://github.com/rock-ttml/ttml-editor/issues/new/choose) | Bug 报告与功能建议（带版本、设备 / 浏览器、复现步骤与样本） |
| 安全问题 | 不要公开开 Issue，见 [SECURITY.md](SECURITY.md)；其余见 [SUPPORT.md](SUPPORT.md) |

- 刷新后仍是旧版，先清浏览器缓存再试。
- 引用本项目可用仓库页的「Cite this repository」（[CITATION.cff](CITATION.cff)）。

## 开源与贡献

- 贡献代码：[贡献指南](CONTRIBUTING.md) · [行为准则](CODE_OF_CONDUCT.md)
- 更新记录：[CHANGELOG.md](CHANGELOG.md) · [发行版](https://github.com/rock-ttml/ttml-editor/releases)
- 歌词贡献不用写代码：工具里登录 GitHub 一键贡献即可；代码贡献先看贡献指南，注音逐段对齐、歌词板隔离等硬规格不要改坏

## 版权声明

© 2026 rock-ttml · 运营者 Rock。本项目以 [AGPL-3.0](LICENSE) 许可证开源：可自由使用与修改，改后对外提供服务须公开源码。歌词内容版权归原作者所有，歌词仓库仅作学习交流；第三方词库与参考项目授权见[鸣谢](#鸣谢)与使用须知版权节。

<sub>TTML Editor v4.0.0B 预览版 · 正式版 v4.0.0 · rock-ttml 发布</sub>
