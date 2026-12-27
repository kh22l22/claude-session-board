import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import board  # noqa: E402
import demo  # noqa: E402


def record(**extra):
    return dict({"lastAssistantUuid": "u1", "lastActivityAt": 10, "lastFocusedAt": 20}, **extra)


class ClassifyTest(unittest.TestCase):
    def state(self, d, proc=None):
        return board.classify(d, proc)[0]

    def test_question_that_blocks_is_waiting(self):
        d = record(postTurnSummary={"summarizes_uuid": "u1", "status_category": "blocked",
                                    "needs_action": "Go?", "asks_user": True})
        self.assertEqual(self.state(d), "waiting")
        self.assertEqual(board.classify(d, None)[1], "Go?")

    def test_optional_next_step_is_decide(self):
        d = record(answerBox={"afterUuid": "u1", "ask": "Do more?"})
        self.assertEqual(self.state(d), "decide")

    def test_stale_question_is_ignored(self):
        d = record(answerBox={"afterUuid": "old", "ask": "Do more?"})
        self.assertEqual(self.state(d), "idle")

    def test_error_is_failed_unless_running_again(self):
        d = record(error="boom", errorAt=1)
        self.assertEqual(self.state(d), "failed")
        self.assertEqual(self.state(d, {"status": "busy"}), "working")

    def test_permission_prompt_is_waiting(self):
        self.assertEqual(self.state(record(), {"status": "waiting", "waitingFor": "permission prompt"}), "waiting")

    def test_unopened_result_is_unread(self):
        self.assertEqual(self.state(record(lastActivityAt=30)), "unread")

    def test_folder_name(self):
        self.assertEqual(board.folder_name("C:\\code\\shop\\"), "shop")
        self.assertEqual(board.folder_name("C:\\x\\scratch-2026-01-01-abc"), "")


class DemoTest(unittest.TestCase):
    def test_every_language_has_every_card(self):
        for lang in demo.LANGS:
            self.assertEqual(len(demo.snapshot(lang, 14)["cards"]), len(demo.CARDS))


if __name__ == "__main__":
    unittest.main()
