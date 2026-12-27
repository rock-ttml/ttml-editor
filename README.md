<p align="center"><img alt="TTML 修改" src="assets/hero-white-v2.svg" width="920"></p>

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
</p>

<p align="center"><sub>v3.0.8 · GitHub Pages 为最新版 · EdgeOne 暂时是旧版</sub></p>

<p align="center"><a href="https://github.com/rock-ttml/ttml-editor/releases/tag/v3.0.8"><img alt="v3.0.8" src="assets/release-v308-v2.svg" width="920"></a></p>

浏览器里就能用的歌词助手：载入歌曲或歌词，注音、翻译、打轴、逐行编辑都在本机完成，再导出或一键贡献到歌词仓库。单文件工具，不用安装。

## 快速开始

1. 打开[在线使用](https://rock-ttml.github.io/ttml-editor/)（GitHub Pages 为最新版），或从[发行版](https://github.com/rock-ttml/ttml-editor/releases/latest)下载单文件离线用。EdgeOne 入口暂时是旧版。
2. 载入歌曲文件或歌词文件，也可以直接粘贴歌词。歌曲的元数据与内嵌 TTML 会自动识别载入；LRC / QRC / KRC / YRC / SRT / ASS / VTT 按内容识别转 TTML。
3. 在处理区生成注音或翻译，或点「开始打轴」逐字 / 逐行对时间轴；逐行编辑里改单行。
4. 在歌词板预览逐字效果，确认后复制、导出，或登录 GitHub 一键贡献。搜索歌词不用登录。

详细用法见[使用须知](https://rock-ttml.github.io/ttml-editor/notice.html)。

## 能做什么

<p align="center"><img alt="载入" src="assets/card-load.svg" width="920"></p>
<p align="center"><img alt="处理" src="assets/card-process.svg" width="920"></p>
<p align="center"><img alt="预览" src="assets/card-preview.svg" width="920"></p>
<p align="center"><img alt="导出" src="assets/card-export.svg" width="920"></p>

| 板块 | 做什么 |
| --- | --- |
| **载入** | 歌曲 / 歌词 / 粘贴集中一个入口；元数据、音质、Hi-Res、Dolby Atmos 真解析；内嵌 TTML 自动载入 |
| **处理** | 注音与翻译生成，进度绑定对应歌词行；简繁词级互转按词义选字（着 / 著、变 / 變、乐 / 樂） |
| **预览** | 歌词板多行并行逐字显示，注音在上、译文在下，背景歌词与声部动画一致 |
| **打轴** | 独立打轴页：逐字 / 逐行、多行跟随、每字上下时间、背景歌词进列、声部与段落、波形进度、起始 / 连续 / 结束、一键分词 |
| **逐行编辑** | 本行翻译、试听、时间微调、复制 / 删除 / 插入 / 合并 / 拆分、声部与背景、批量操作、撤销重做、单行简繁 |
| **导出** | 复制歌词 / 贡献歌词 / 导出歌词；格式菜单选 TTML 逐字 / 逐行、LRC，或嵌入 MP3 / FLAC / M4A |

### 注音

<p align="center"><img alt="注音" src="assets/card-roman.svg" width="920"></p>

- 50 种语言，自动识别与手动选择一一对应，导出标签统一 `xx-Latn`，不串语言；吴语只保留一个「吴语」
- 本地词库与大模型互补：本地优先、大模型只补缺字；自动分词、逐段与原文时间对齐，光锥音乐里完整显示
- 日语只出日语罗马音；粤语出粤拼、默认不带声调数字；拉丁词混排不注音
- 方言单字读音来自汉字音典（MCPDict）字表，词库来源标在注音菜单与使用须知
- 歌名、艺人、作词作曲等开头信息不注音；外语信息可翻译，人名机构保留

### 翻译与大模型

<p align="center"><img alt="翻译" src="assets/card-translate.svg" width="920"></p>

- **整行语义翻译**：整行理解后再译，不逐段拼贴；拉长重复先还原、混排外文融入整句、残留外文复检，拼贴不交付；背景歌词也翻（去整行外层括号、紧贴背景歌词下方），人名不丢，用词唯美保留歌词感
- **默认免费，也可接大模型**：不填 Key 用免费翻译；填 Key 可选 21 家现行模型 + 自定义接口，列表随各家最新模型更新、旧模型名自动迁移，官方 LOGO 随当前模型切换
- **本地优先、大模型补缺**：注音本地词库优先保准，大模型只补缺字不互相覆盖；翻译与注音都尽量省 tokens，长行不截断
- **配置加密记忆**：大模型配置 AES-GCM + IndexedDB 设备密钥加密存本机，Key 无明文落盘，刷新自动恢复、无需解锁密码；各站点各浏览器不共用，防串户
- **额度饼图**：设置里任何模型都有额度与 tokens 用量饼图，收起时也可见，显示具体模型与档位、高 / 低峰标识、剩余额度自动更新与预估费用；官方口径查不到不编总额度
- **Key 安全**：Key 只存本机浏览器，点显示才明文、隐藏回掩码，导出歌词不带 Key；歌词只发到你选的服务商，不经第三方服务器
- **失败重试**：单行失败不拖垮整首，成功行保留、失败行留旧版可单独重试；生成拆批重试与兜底，进度绑定对应歌词行不悬浮

### 歌词仓库

<p align="center"><img alt="歌词仓库" src="assets/card-repo.svg" width="920"></p>

登录 GitHub 后一键贡献到 [rock-ttml/ttml-lyrics](https://github.com/rock-ttml/ttml-lyrics)，自动查重、自动生成发行版，覆盖时发行说明自动补最近修改时间与内容变动表。搜索歌词不用登录，在工具里搜歌名 / 歌手即可预览、下载。

## 工作流

1. **载入**：歌曲字节先缓存，元数据与内嵌 TTML 从缓存读，换歌原子覆盖可撤销。
2. **注音**：逐段与正文 span 一一对齐生成，单行失败不拖垮整首，成功行保留、失败行可单独重试。
3. **翻译**：整行语义理解，残留外文复检，拼贴不交付。
4. **预览**：歌词板按声部左右排布，当前行高亮、上下行按距离模糊淡出。
5. **导出 / 贡献**：导出概览是实际变化摘要；贡献自动查重，同名覆盖保留原歌名歌手与文件名。

> 隐私：歌词和歌曲只在本机浏览器处理、不上传。填大模型 Key 时歌词会发到你选的服务商；一键贡献会把歌词公开到歌词仓库。

## 部署与版本

| 入口 | 状态 |
| --- | --- |
| [GitHub Pages](https://rock-ttml.github.io/ttml-editor/) | 最新版，小步更新直接上页面 |
| EdgeOne | 暂时是旧版，同步后两个入口为同一份工具 |
| [发行版](https://github.com/rock-ttml/ttml-editor/releases/latest) | v3.0.8 单文件下载，旧版保留 |
| [使用须知](https://rock-ttml.github.io/ttml-editor/notice.html) | 用法、打轴说明、版权与词库来源、联系方式 |
| [歌词仓库](https://github.com/rock-ttml/ttml-lyrics) | 一键贡献与免登录搜索 |

## 更新日志

<!-- changelog:start -->
<p align="center"><img alt="更新日志：v3.0.8 之后未发版的更新" src="assets/changelog.svg?v=6909cad8" width="920"></p>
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

## 开源与贡献

本项目以 [AGPL-3.0](LICENSE) 许可证开源：改了对外提供服务，须公开源码。

- 贡献代码：[贡献指南](CONTRIBUTING.md) · [行为准则](CODE_OF_CONDUCT.md)
- 报告问题：[Issue](https://github.com/rock-ttml/ttml-editor/issues/new/choose) · 安全问题见 [SECURITY.md](SECURITY.md)
- 更新记录：[CHANGELOG.md](CHANGELOG.md) · [发行版](https://github.com/rock-ttml/ttml-editor/releases)

<sub>运营者 Rock</sub>
