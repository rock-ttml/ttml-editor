# 贡献指南

欢迎贡献。TTML Editor（TTML 修改）是单文件网页工具（`index.html`），无构建步骤，浏览器打开即可。

## 提 Issue

- Bug：用 Bug 模板，带版本、设备/浏览器、复现步骤，有截图或样本文件最好。
- 功能：用功能模板，说清想解决什么问题。
- 安全问题不要公开开 Issue，见 [SECURITY.md](SECURITY.md)。

## 提 Pull Request

1. Fork 本仓库，改动尽量小而聚焦，一次 PR 只做一件事。
2. 改 UI 先看实际页面效果；歌词板与板外 UI 隔离，不要顺手改歌词板。
3. 注音必须逐段与正文 span 一一对齐（begin/end 一致），禁止跨段合并；歌名、艺人、创作者信息不注音。
4. 改完本地打开 `index.html` 自测：页面能进、按钮能点、导出文件正常。
5. 不要改版号、不要新建发行版，维护者统一发布。
6. 提交信息写清改了什么。

## 歌词贡献

歌词本身请到歌词仓库 [rock-ttml/ttml-lyrics](https://github.com/rock-ttml/ttml-lyrics)，或在工具里登录 GitHub 一键贡献。

## 许可证

提交贡献即表示同意以 [AGPL-3.0](LICENSE) 许可证发布你的改动。参与前请读 [行为准则](CODE_OF_CONDUCT.md)。
