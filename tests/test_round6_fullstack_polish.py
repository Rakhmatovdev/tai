"""Fullstack quality & security regression tests (Round 6): API hardening, SQLite indexes, BI analytics, and sparkline UI."""
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from fastapi.testclient import TestClient
from PyQt6.QtWidgets import QApplication

import brave_i18n
import brave_language_tutor as tutor_mod
import ui
from brave_history import HistoryStore
from core import workspace_store
from dashboard import server as dash_server
from memory import config_manager


class Round6BackendSecurityTests(unittest.TestCase):
    def _client(self, tmp_uploads: Path) -> tuple[dash_server.DashboardServer, TestClient]:
        srv = dash_server.DashboardServer()
        srv._uploads_dir = tmp_uploads
        return srv, TestClient(srv.app)

    def test_security_headers_and_malformed_json_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            srv, client = self._client(Path(tmp))
            res_login = client.post("/login", content="{not-json", headers={"Content-Type": "application/json"})
            self.assertEqual(res_login.status_code, 400)
            self.assertEqual(res_login.headers.get("x-content-type-options"), "nosniff")
            self.assertEqual(res_login.headers.get("x-frame-options"), "DENY")
            self.assertEqual(res_login.headers.get("cache-control"), "no-store")

            pin = srv.new_key()
            ok_login = client.post("/login", json={"pin": pin})
            self.assertEqual(ok_login.status_code, 200)
            token = ok_login.json()["token"]
            hdrs = {"Authorization": f"Bearer {token}"}

            bad_cmd = client.post("/api/command", content="[1, 2]", headers={**hdrs, "Content-Type": "application/json"})
            self.assertEqual(bad_cmd.status_code, 400)

            long_cmd = client.post("/api/command", json={"text": "x" * 8500}, headers=hdrs)
            self.assertEqual(long_cmd.status_code, 413)

    def test_login_rate_limits_after_repeated_failures_and_prunes_expired_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            srv, client = self._client(Path(tmp))
            expired_key = srv.new_key(expiry_secs=-10)
            valid_key = srv.new_key(expiry_secs=120)

            for _ in range(dash_server._AUTH_MAX_ATTEMPTS):
                fail = client.post("/login", json={"pin": expired_key})
                self.assertEqual(fail.status_code, 401)
            self.assertNotIn(expired_key, srv._pending_keys)

            blocked = client.post("/login", json={"pin": valid_key})
            self.assertEqual(blocked.status_code, 429)
            self.assertIn("retry-after", {k.lower(): v for k, v in blocked.headers.items()})

            # Valid key must remain unused while blocked; clearing limiter lets legitimate user authenticate
            srv._clear_auth_failures("testclient")
            recovered = client.post("/login", json={"pin": valid_key})
            self.assertEqual(recovered.status_code, 200)

    def test_upload_error_does_not_leak_internal_paths_and_ws_ignores_non_dict_frames(self):
        with tempfile.TemporaryDirectory() as tmp:
            srv, client = self._client(Path(tmp))
            pin = srv.new_key()
            token = client.post("/login", json={"pin": pin}).json()["token"]

            with patch("builtins.open", side_effect=OSError(f"Permission denied: {tmp}/secret_disk")):
                res = client.post(
                    "/api/upload",
                    files={"file": ("hello.txt", b"payload", "text/plain")},
                    headers={"Authorization": f"Bearer {token}"},
                )
            self.assertEqual(res.status_code, 500)
            self.assertEqual(res.json()["error"], "Failed to store uploaded file")
            self.assertNotIn("secret_disk", res.text)

            with client.websocket_connect(f"/ws?token={token}") as ws:
                ws.send_json(["not", "a", "dict"])
                ws.send_json({"type": "command", "text": "salom"})
                # Give event loop a brief tick to queue command cleanly
                for _ in range(20):
                    if not srv._command_queue.empty():
                        break
                    time.sleep(0.01)
                self.assertFalse(srv._command_queue.empty())
                self.assertEqual(srv._command_queue.get_nowait(), "salom")

    def test_history_store_creates_expected_search_indexes(self):
        store = HistoryStore(":memory:")
        try:
            names = {
                row[0]
                for row in store.db.execute(
                    "SELECT name FROM sqlite_master WHERE type='index'"
                ).fetchall()
            }
            self.assertTrue({"messages_chat", "chats_updated", "chat_org_pinned", "chat_tags_tag"}.issubset(names))
        finally:
            store.close()


class Round6AnalyticsAndUiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        cls.temp = tempfile.TemporaryDirectory()
        cls.config = Path(cls.temp.name) / "settings.json"
        cls.patches = [
            patch.object(ui, "API_FILE", cls.config),
            patch.object(config_manager, "CONFIG_FILE", cls.config),
            patch.object(workspace_store, "directory", return_value=Path(cls.temp.name)),
            patch.object(ui.MainWindow, "_check_config", return_value=True),
            patch.object(ui.MainWindow, "_check_autostart", return_value=False),
        ]
        for p in cls.patches:
            p.start()
        cls.win = ui.MainWindow("")
        cls.win.show()
        cls.app.processEvents()

    @classmethod
    def tearDownClass(cls):
        brave_i18n.set_language("uz")
        cls.win.close()
        cls.win.deleteLater()
        cls.app.processEvents()
        for p in reversed(cls.patches):
            p.stop()
        cls.temp.cleanup()

    def setUp(self):
        brave_i18n.set_language("uz")
        tutor = self.win._language_tutor
        tutor.state["vocab_bank"] = []
        tutor.state["mistake_log"] = []
        tutor_mod.save_state(tutor.state)
        workspace_store.write("tutor-streak.json", {})

    def test_compute_study_analytics_handles_empty_and_7_day_window_grain(self):
        empty = tutor_mod.compute_study_analytics({"target_language": "en"}, {}, {}, today_iso="2026-12-29")
        self.assertEqual(empty["mastery_pct"], 0)
        self.assertEqual(empty["due_today"], 0)
        self.assertEqual(empty["week_xp"], 0)
        self.assertEqual(len(empty["sparkline"]), 7)

        analytics = tutor_mod.compute_study_analytics(
            state={
                "target_language": "en",
                "vocab_bank": [
                    {"word": "a", "meaning": "1", "lang": "en", "mastered": True, "next_review": "2026-12-31"},
                    {"word": "b", "meaning": "2", "lang": "en", "mastered": False},
                    {"word": "c", "meaning": "3", "lang": "en", "mastered": True, "next_review": "2026-12-29"},
                ],
                "mistake_log": [{"question": "Q", "lang": "en"}],
            },
            streak_stats={
                "daily_goal": 50,
                "xp_by_day": {
                    "2026-12-20": 999,  # outside 7-day window; must be excluded
                    "2026-12-25": 20,
                    "2026-12-29": 50,
                },
            },
            skill_counts={"speaking": 4, "grammar": 0, "writing": 2},
            today_iso="2026-12-29",
        )
        self.assertEqual(analytics["total_vocab"], 3)
        self.assertEqual(analytics["mastered"], 2)
        self.assertEqual(analytics["mastery_pct"], 67)
        self.assertEqual(analytics["due_today"], 2)
        self.assertEqual(analytics["week_xp"], 70)
        self.assertEqual(analytics["week_active_days"], 2)
        self.assertEqual(analytics["avg_daily_xp"], 10.0)
        self.assertEqual(analytics["mistake_count"], 1)
        self.assertEqual(analytics["weakest_skill_count"], 0)

    def test_academy_hub_displays_analytics_strip_and_translates(self):
        tutor = self.win._language_tutor
        tutor.record_study_session(xp=30)
        stats = tutor.get_streak_stats()
        self.assertGreaterEqual(sum(stats["xp_by_day"].values()), 30)

        for lang, expected_prefix in (
            ("uz", "⏳ Navbat:"),
            ("en", "⏳ Due:"),
            ("ru", "⏳ Повтор:"),
        ):
            brave_i18n.set_language(lang)
            hub = tutor_mod.AcademyHubDialog(tutor)
            try:
                self.assertTrue(hub.analytics_lbl.text().startswith(expected_prefix))
                self.assertIn("30 XP", hub.analytics_lbl.text())
            finally:
                hub.close()
                hub.deleteLater()


if __name__ == "__main__":
    unittest.main()
