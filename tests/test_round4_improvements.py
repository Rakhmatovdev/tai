"""Unit and UI regression tests for Round 4 improvements: path traversal hardening, xrandr no-shell, vocab CSV/Anki import & edit, Mistake Bank speech, and export i18n."""
import asyncio
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtWidgets import QApplication, QPushButton

import brave_chat_tools
import brave_i18n
import brave_language_tutor as tutor_mod
import ui
from actions import computer_settings
from core import workspace_store
from dashboard import server as dash_server
from memory import config_manager


class Round4CoreAndSecurityTests(unittest.TestCase):
    def test_safe_upload_filename_strips_traversal_and_unsafe_chars(self):
        self.assertEqual(dash_server.safe_upload_filename("../../etc/passwd"), "passwd")
        self.assertEqual(dash_server.safe_upload_filename(r"..\..\secret:name?.txt"), "secret_name_.txt")
        self.assertEqual(dash_server.safe_upload_filename("..."), "upload")
        self.assertEqual(dash_server.safe_upload_filename("report 2026.pdf"), "report 2026.pdf")

    def test_dashboard_download_blocks_traversal_and_allows_valid_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            uploads = Path(tmp)
            valid = uploads / "notes.txt"
            valid.write_text("ok", encoding="utf-8")
            (uploads.parent / "outside.txt").write_text("secret", encoding="utf-8")

            if dash_server._DEPS_OK:
                srv = dash_server.DashboardServer()
                srv._uploads_dir = uploads
                srv._tokens.add("tok123")
                app = srv._build_app()
                route = next(r for r in app.routes if getattr(r, "path", "") == "/uploads/{filename}")
                bad = asyncio.run(route.endpoint("..", token="tok123"))
                self.assertEqual(bad.status_code, 400)
                bad_slash = asyncio.run(route.endpoint("../outside.txt", token="tok123"))
                self.assertEqual(bad_slash.status_code, 400)
                missing = asyncio.run(route.endpoint("outside.txt", token="tok123"))
                self.assertEqual(missing.status_code, 404)
                good = asyncio.run(route.endpoint("notes.txt", token="tok123"))
                self.assertEqual(Path(good.path).resolve(), valid.resolve())

    def test_no_shell_true_in_actions_or_dashboard(self):
        root = Path(__file__).resolve().parents[1]
        for folder in ("actions", "dashboard"):
            for py_file in (root / folder).glob("*.py"):
                text = py_file.read_text(encoding="utf-8")
                self.assertNotIn("shell=True", text, f"Unexpected shell=True in {py_file}")
                self.assertNotIn("shell = True", text, f"Unexpected shell = True in {py_file}")

    def test_linux_xrandr_brightness_adjusts_and_clamps_without_shell(self):
        fake_verbose = Mock(returncode=0, stdout="HDMI-1 connected 1920x1080+0+0\n\tBrightness: 0.95\n")
        fake_set = Mock(returncode=0)
        with patch.object(computer_settings.subprocess, "run", side_effect=[fake_verbose, fake_set]) as mock_run:
            self.assertTrue(computer_settings._adjust_linux_xrandr_brightness(+0.1))
            self.assertEqual(mock_run.call_count, 2)
            second_args, second_kwargs = mock_run.call_args_list[1]
            self.assertEqual(second_args[0], ["xrandr", "--output", "HDMI-1", "--brightness", "1.00"])
            self.assertNotIn("shell", second_kwargs)

    def test_export_html_follows_active_i18n_language(self):
        try:
            brave_i18n.set_language("en")
            doc_en = brave_chat_tools.export_html([("user", "Hi", "12:00")], assistant_name="TAI")
            self.assertIn('<html lang="en">', doc_en)
            self.assertIn("<title>TAI — Conversation</title>", doc_en)

            brave_i18n.set_language("ru")
            doc_ru = brave_chat_tools.export_html([("user", "Привет", "12:00")], assistant_name="TAI")
            self.assertIn('<html lang="ru">', doc_ru)
            self.assertIn("<title>TAI — Диалог</title>", doc_ru)
        finally:
            brave_i18n.set_language("uz")


class Round4TutorUiTests(unittest.TestCase):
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
        self.win._language_tutor.state["vocab_bank"] = []
        self.win._language_tutor.state["mistake_log"] = []
        tutor_mod.save_state(self.win._language_tutor.state)

    def test_import_vocab_csv_and_anki_roundtrip_preserves_srs_progress(self):
        tutor = self.win._language_tutor
        tutor.add_vocab_entry("coherent", "mantiqiy va izchil", "coherent essay", "co+here")
        tutor.update_vocab_progress("coherent", mastered=True, rating="easy")
        # Editing an existing word preserves SRS mastery rather than resetting it
        tutor.add_vocab_entry("coherent", "izchil, ravon (C1)", "coherent argument", "co+here")
        coherent_row = next(v for v in tutor.state["vocab_bank"] if v["word"] == "coherent")
        self.assertTrue(coherent_row["mastered"])

        anki_tsv = tutor.export_vocab_anki()
        tutor.delete_vocab_entry("coherent")
        imported = tutor.import_vocab_text(anki_tsv)
        self.assertEqual(imported, 1)
        restored = next(v for v in tutor.state["vocab_bank"] if v["word"] == "coherent")
        self.assertEqual(restored["meaning"], "izchil, ravon (C1)")
        self.assertEqual(restored["collocation"], "coherent argument")
        self.assertEqual(restored["mnemonic"], "co+here")

        csv_text = "Word,Meaning,Collocation,Mnemonic\nephemeral,o'tkinchi,ephemeral fame,e+phemera\npragmatic,amaliy,pragmatic approach,pragma\n"
        self.assertEqual(tutor.import_vocab_text(csv_text), 2)
        words = {v["word"] for v in tutor.state["vocab_bank"]}
        self.assertTrue({"coherent", "ephemeral", "pragmatic"}.issubset(words))

    def test_academy_vocab_card_edit_and_english_rendering(self):
        tutor = self.win._language_tutor
        tutor.add_vocab_entry("eloquent", "notiq (C1)", "an eloquent speech", "eloqu")
        brave_i18n.set_language("en")
        hub = tutor_mod.AcademyHubDialog(tutor)
        try:
            btn_texts = [b.text() for b in hub.findChildren(QPushButton)]
            self.assertIn("📤 Import", btn_texts)
            self.assertIn("Professor Analysis →", btn_texts)
            edit_btn = next(b for b in hub.findChildren(QPushButton) if b.text() == "✏️")
            edit_btn.click()
            self.assertEqual(hub.word_in.text(), "eloquent")
            self.assertEqual(hub.meaning_in.text(), "notiq (C1)")
            self.assertEqual(hub.colloc_in.text(), "an eloquent speech")
        finally:
            hub.close()
            hub.deleteLater()

    def test_mistake_bank_pronounce_button_speaks_correct_answer(self):
        tutor = self.win._language_tutor
        tutor.state["mistake_log"] = [{
            "question": "Choose correct form",
            "chosen": "He go",
            "correct": "He goes to school",
            "lang": "en",
            "date": "2026-12-17",
        }]
        dlg = tutor_mod.MistakeBankDialog(tutor)
        try:
            say_btn = next(b for b in dlg.findChildren(QPushButton) if b.text() == "🔊")
            with patch.object(tutor, "speak_word") as mock_speak:
                say_btn.click()
                mock_speak.assert_called_once_with("He goes to school")
        finally:
            dlg.close()
            dlg.deleteLater()


if __name__ == "__main__":
    unittest.main()
