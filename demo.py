"""Made-up sessions for `python board.py --demo`. Nothing here is read from your PC."""
import time

LANGS = ("en", "ko", "ja", "zh")

# (state, minutes ago, folder, scheduled, failed before,
#  {lang: (title, question, recap, [options])})
CARDS = [
    ("waiting", 3, "web-shop", False, 0, {
        "en": ("Checkout page redesign", "Ship the one-page layout or keep two steps?", "Both versions are built and pass the tests.", ["One page", "Two steps"]),
        "ko": ("결제 화면 새 디자인", "한 쪽짜리로 낼까요, 두 단계를 유지할까요?", "두 안 모두 만들었고 시험을 통과했습니다.", ["한 쪽짜리", "두 단계"]),
        "ja": ("決済画面のリニューアル", "1ページ版にしますか、2段階のままにしますか?", "両方の案を作り、テストに通りました。", ["1ページ版", "2段階"]),
        "zh": ("结账页面改版", "改成单页,还是保留两步?", "两个版本都已完成并通过测试。", ["单页", "两步"]),
    }),
    ("waiting", 26, "data-pipeline", False, 0, {
        "en": ("Monthly report pipeline", "Delete the 3 old tables now?", "The new tables match the old totals.", ["Delete them", "Keep for a week"]),
        "ko": ("월간 보고서 파이프라인", "옛 표 3개를 지금 지울까요?", "새 표의 합계가 옛 표와 일치합니다.", ["지우기", "일주일 보관"]),
        "ja": ("月次レポートの処理", "古いテーブル3つを今削除しますか?", "新しいテーブルの合計は以前と一致します。", ["削除する", "1週間残す"]),
        "zh": ("月度报表流水线", "现在删除 3 张旧表吗?", "新表的合计与旧表一致。", ["删除", "保留一周"]),
    }),
    ("failed", 58, "news-digest", True, 2, {
        "en": ("Morning news digest", "API Error: Can't reach the API server (ENOTFOUND)", "", []),
        "ko": ("아침 뉴스 요약", "API Error: Can't reach the API server (ENOTFOUND)", "", []),
        "ja": ("朝のニュース要約", "API Error: Can't reach the API server (ENOTFOUND)", "", []),
        "zh": ("早间新闻摘要", "API Error: Can't reach the API server (ENOTFOUND)", "", []),
    }),
    ("decide", 95, "mobile-app", False, 0, {
        "en": ("Offline mode", "Start on sync conflicts next?", "Offline reading works.", ["Yes, start", "Later"]),
        "ko": ("오프라인 모드", "다음으로 동기화 충돌을 처리할까요?", "오프라인 읽기가 동작합니다.", ["시작해 줘", "나중에"]),
        "ja": ("オフラインモード", "次に同期の競合に取りかかりますか?", "オフラインでの閲覧が動きます。", ["始めて", "後で"]),
        "zh": ("离线模式", "接下来处理同步冲突吗?", "离线阅读已可用。", ["开始", "以后再说"]),
    }),
    ("working", 1, "api-server", False, 0, {
        "en": ("Fix flaky login test", "", "", []),
        "ko": ("가끔 실패하는 로그인 시험 고치기", "", "", []),
        "ja": ("不安定なログインテストの修正", "", "", []),
        "zh": ("修复不稳定的登录测试", "", "", []),
    }),
    ("unread", 140, "docs-site", False, 0, {
        "en": ("Install guide", "", "Rewrote the guide and checked every link.", []),
        "ko": ("설치 안내서", "", "안내서를 다시 쓰고 링크를 모두 확인했습니다.", []),
        "ja": ("インストールガイド", "", "ガイドを書き直し、リンクをすべて確認しました。", []),
        "zh": ("安装指南", "", "重写了指南并检查了所有链接。", []),
    }),
]


def snapshot(lang, days):
    lang = lang if lang in LANGS else "en"
    now = time.time() * 1000
    cards = []
    for i, (state, minutes, folder, scheduled, failed, text) in enumerate(CARDS):
        title, ask, recap, options = text[lang]
        cards.append({
            "id": "demo_%d" % i,
            "title": title,
            "folder": folder,
            "state": state,
            "ask": ask,
            "approval": False,
            "recap": recap,
            "options": [{"label": o, "line": ""} for o in options],
            "at": now - minutes * 60000,
            "key": "" if state in ("working", "idle") else "demo_%d|%s" % (i, state),
            "scheduled": scheduled,
            "archived": False,
            "failedBefore": failed,
        })
    return {"now": now, "days": days, "demo": True, "scanned": len(cards), "skipped": 0, "cards": cards}
