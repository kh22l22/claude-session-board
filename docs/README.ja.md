<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/logo-dark.svg">
    <img src="images/logo-light.svg" width="420" alt="Claude Session Board">
  </picture>
</p>
<p align="center">
  <b>Claude デスクトップアプリの全セッションを1ページで確認し、返事待ちになったら通知します。</b>
</p>
<p align="center">
  <a href="../README.md">English</a> · <a href="README.ko.md">한국어</a> · <b>日本語</b> · <a href="README.zh-CN.md">简体中文</a>
</p>
<p align="center"><img src="images/hero.ja.png" width="860" alt="架空のセッションを表示したボードと通知のイラスト"></p>

## はじめる

Windows 10/11、Claude デスクトップアプリ(Code タブ)、Python 3.8 以上が必要です。

```powershell
git clone https://github.com/kh22l22/claude-session-board.git
cd claude-session-board
.\start.cmd
```

http://localhost:8787 が開きます。「通知をオンにする」を押し、タブを開いたままにしてください。停止は `stop.cmd` です。`python board.py --demo` で架空データを試せます。

## ご注意

- アプリ内部の非公式なファイル形式を読むため、アップデートで動かなくなることがあります。
- 表示専用です。承認や返信はアプリで行います。
- `127.0.0.1` のみで動き、外部通信はしません。パスワードがないため、共有PCでは使わないでください。
- 初期版です。通知のポップアップ、セッションを開くリンク、承認待ちの表示は実際のセッションでは未確認です。

[MIT ライセンス](../LICENSE)。Claude は Anthropic の商標です。本プロジェクトは Anthropic の公式製品ではありません。
