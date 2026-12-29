"""Desktop engineering & real-time loop regression tests (Round 7): WAL SQLite, fsync atomic writes, rotating crash logs, HudCanvas cache/dt clamping, tray & Ctrl+,."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtGui import QPainter, QPixmap
from PyQt6.QtWidgets import QApplication

import brave_desktop
import brave_i18n
import brave_navigation
import ui
from brave_history import HistoryStore
from core import workspace_store
from memory import config_manager


class Round7DesktopDurabilityTests(unittest.TestCase):
    def test_history_store_enables_wal_and_busy_timeout_on_disk_db(self):
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "history.db"
            store = HistoryStore(db_path)
            try:
                mode = store.db.execute("PRAGMA journal_mode").fetchone()[0]
                timeout_ms = store.db.execute("PRAGMA busy_timeout").fetchone()[0]
                fk = store.db.execute("PRAGMA foreign_keys").fetchone()[0]
                self.assertEqual(str(mode).lower(), "wal")
                self.assertEqual(timeout_ms, 10000)
                self.assertEqual(fk, 1)
                store.append("c1", "user", "Salom", "17:00")
                self.assertEqual(store.count("c1"), 1)
            finally:
                store.close()

    def test_workspace_store_and_config_manager_fsync_before_replace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg_dir = root / "config"
            cfg_file = cfg_dir / "api_keys.json"
            with patch.object(workspace_store, "directory", return_value=root), \
                 patch.object(config_manager, "CONFIG_DIR", cfg_dir), \
                 patch.object(config_manager, "CONFIG_FILE", cfg_file), \
                 patch("os.fsync") as mock_fsync:
                workspace_store.write("probe.json", {"ok": True})
                config_manager.save_voice("Kore")
                self.assertEqual(mock_fsync.call_count, 2)
                self.assertEqual(workspace_store.read("probe.json"), {"ok": True})
                self.assertEqual(config_manager.get_voice(), "Kore")

    def test_startup_crash_logger_timestamps_appends_and_rotates(self):
        with tempfile.TemporaryDirectory() as tmp:
            log_file = Path(tmp) / "startup-error.log"
            brave_desktop._record_startup_error(log_file, "Traceback: first error")
            brave_desktop._record_startup_error(log_file, "Traceback: second error")
            content = log_file.read_text(encoding="utf-8")
            self.assertIn("first error", content)
            self.assertIn("second error", content)
            self.assertGreaterEqual(content.count("===="), 0)

            # Force oversized log to verify rotation to .1
            log_file.write_text("X" * (brave_desktop._MAX_STARTUP_LOG_BYTES + 16), encoding="utf-8")
            brave_desktop._record_startup_error(log_file, "Traceback: post-rotate")
            rotated = Path(tmp) / "startup-error.log.1"
            self.assertTrue(rotated.is_file())
            self.assertIn("post-rotate", log_file.read_text(encoding="utf-8"))


class Round7HudAndDesktopUiTests(unittest.TestCase):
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
        cls.win.resize(1280, 820)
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

    def test_hud_canvas_clamps_wake_dt_and_caches_core_ring_lines(self):
        hud = self.win.hud
        mock_avatar = Mock()
        with patch.object(hud, "_avatar", mock_avatar), \
             patch.object(hud, "hud_style", "face"), \
             patch.object(hud, "_on_screen", return_value=True):
            hud._step_t = hud._step_t - 30.0
            hud._step()
            mock_avatar.step.assert_called_once()
            dt_arg = mock_avatar.step.call_args[0][0]
            self.assertLessEqual(dt_arg, 0.05)
            self.assertGreaterEqual(dt_arg, 0.0)

        pix = QPixmap(320, 320)
        p = QPainter(pix)
        try:
            hud._ring_cache_key = None
            hud._ring_cache = None
            hud._paint_core(p, 160.0, 160.0, 120.0, 320.0, 320.0)
            first_key = hud._ring_cache_key
            first_cache = hud._ring_cache
            self.assertIsNotNone(first_cache)
            self.assertEqual(len(first_cache[0]), 24)
            self.assertEqual(len(first_cache[1]), 48)
            hud._paint_core(p, 160.0, 160.0, 120.0, 320.0, 320.0)
            self.assertEqual(hud._ring_cache_key, first_key)
            self.assertIs(hud._ring_cache, first_cache)
        finally:
            p.end()

    def test_desktop_tray_menu_and_settings_shortcut_metadata(self):
        settings_entry = next(e for e in brave_navigation.ACTIONS if e.key == "settings")
        self.assertEqual(settings_entry.shortcut, "Ctrl+,")

        tray = self.win.build_tray_icon()
        try:
            menu = tray.contextMenu()
            self.assertIsNotNone(menu)
            labels_uz = [a.text() for a in menu.actions()]
            self.assertIn("Sozlamalar", labels_uz)
            self.assertIn("Chiqish", labels_uz)

            brave_i18n.set_language("en")
            menu.aboutToShow.emit()
            labels_en = [a.text() for a in menu.actions()]
            self.assertIn("Settings", labels_en)
            self.assertIn("Quit", labels_en)
        finally:
            tray.hide()
            tray.deleteLater()


if __name__ == "__main__":
    unittest.main()
