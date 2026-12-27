<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/logo-dark.svg">
    <img src="images/logo-light.svg" width="420" alt="Claude Session Board">
  </picture>
</p>
<p align="center">
  <b>Claude 데스크톱 앱의 모든 세션을 한 화면에서 보고, 나를 기다리면 알림을 받습니다.</b><br>
  답 대기, 실패, 완료를 세션이 물어본 질문과 함께 보여 줍니다.
</p>
<p align="center">
  <a href="../README.md">English</a> · <b>한국어</b> · <a href="README.ja.md">日本語</a> · <a href="README.zh-CN.md">简体中文</a>
</p>
<p align="center"><img src="images/hero.ko.png" width="860" alt="가짜 예시 세션이 있는 상황판과 답 대기 알림을 그린 그림"></p>

## 보이는 것

| | |
| --- | --- |
| **답을 기다림** | 질문이나 승인 때문에 멈춘 세션 |
| **실패** | 마지막 작업이 오류로 끝난 세션 |
| **다음 결정** | 일은 끝났고 다음 단계를 제안한 세션 |
| **새 결과** | 끝났는데 아직 열어 보지 않은 세션 |
| **작업 중** | 지금 일하는 세션 |

카드마다 질문, 짧은 요약, 선택지, **세션 열기** 링크가 있습니다. 예약 작업은 작업마다 카드 하나로 묶습니다.

## 빠른 시작

Windows 10 또는 11, Claude 데스크톱 앱(Code 탭), [Python](https://www.python.org/downloads/windows/) 3.8 이상이 필요합니다. 추가 패키지는 없습니다.

```powershell
git clone https://github.com/kh22l22/claude-session-board.git
cd claude-session-board
.\start.cmd
```

http://localhost:8787 이 열립니다. **알림 켜기**를 누르고 탭을 열어 두세요. 끌 때는 `stop.cmd`를 실행합니다.

git이 없으면 **Code → Download ZIP**으로 받아 풀고 `start.cmd`를 두 번 누르세요. 둘러보기만 하려면 `python board.py --demo`를 실행하면 가짜 세션이 나옵니다.

## 쓰기 전에 알아 두세요

- **비공식 형식:** 앱이 자기용으로 저장한 파일을 읽습니다. 앱이 업데이트되면 깨질 수 있습니다.
- **보기 전용:** 답은 앱에서 합니다. 상황판은 아무것도 승인하거나 보내지 않습니다.
- **내 PC 안에서만:** `127.0.0.1`에서만 열리고, 외부로 요청하지 않으며, 앱 파일을 고치지 않습니다. 암호가 없으니 함께 쓰는 PC에서는 쓰지 마세요.
- **초기 버전:** Windows 11 PC 한 대에서 시험했습니다. 알림 팝업, 세션 열기 이동, 승인 대기 표시는 실제 세션으로 아직 확인하지 못했습니다. [제보](https://github.com/kh22l22/claude-session-board/issues)를 환영합니다.

## 라이선스

[MIT](../LICENSE)

<sub>Claude는 Anthropic의 상표입니다. Anthropic이 만들거나 보증한 제품이 아닙니다.</sub>
