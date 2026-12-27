<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/logo-dark.svg">
    <img src="images/logo-light.svg" width="420" alt="Claude Session Board">
  </picture>
</p>
<p align="center">
  <b>在一个页面查看 Claude 桌面应用的所有会话,需要你时立即提醒。</b>
</p>
<p align="center">
  <a href="../README.md">English</a> · <a href="README.ko.md">한국어</a> · <a href="README.ja.md">日本語</a> · <b>简体中文</b>
</p>
<p align="center"><img src="images/hero.zh.png" width="860" alt="示意图:显示虚构会话的看板和提醒"></p>

## 快速开始

需要 Windows 10/11、Claude 桌面应用(Code 标签页)和 Python 3.8 以上版本。

```powershell
git clone https://github.com/kh22l22/claude-session-board.git
cd claude-session-board
.\start.cmd
```

浏览器会打开 http://localhost:8787。点击“开启提醒”并保持标签页打开。用 `stop.cmd` 停止。`python board.py --demo` 可查看虚构数据。

## 注意事项

- 读取应用内部的非官方文件格式,应用更新后可能失效。
- 仅供查看,批准和回复请在应用中操作。
- 只监听 `127.0.0.1`,不发起任何外部请求。没有密码,请勿在多人共用的电脑上使用。
- 早期版本。提醒弹窗、打开会话链接和待批准状态尚未在真实会话中确认。

[MIT 许可证](../LICENSE)。Claude 是 Anthropic 的商标,本项目并非 Anthropic 官方产品。
