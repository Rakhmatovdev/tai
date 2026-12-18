"""Unit and UI regression tests for Round 5: atomic config_manager, Uzbek TTS routing, Backup/Restore, and full Tutor i18n."""
import json
import os
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtWidgets import QApplication, QPushButton

import brave_i18n
import brave_language_tutor as tutor_mod
import ui
from core import uzbek_tts, workspace_store
from memory import config_manager


class Round5ConfigAndSpeechTests(unittest.TestCase):
    def test_config_manager_concurrent_atomic_updates_lose_no_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg_dir = Path(tmp) / "config"
            cfg_file = cfg_dir / "api_keys.json"
            errors: list[Exception] = []
            with patch.object(config_manager, "CONFIG_DIR", cfg_dir), \
                 patch.object(config_manager, "CONFIG_FILE", cfg_file):

                def worker(idx: int) -> None:
                    try:
                        config_manager.save_plugin_config(f"plug_{idx}", {"token": f"val_{idx}"})
                        config_manager.save_plugin_enabled(f"plug_{idx}", idx % 2 == 0)
                        config_manager.save_voice("Kore")
                        config_manager.save_api_keys("KEY-TEST-1234567890")
                    except Exception as exc:  # pragma: no cover - test failure diagnostic
                        errors.append(exc)

                threads = [threading.Thread(target=worker, args=(i,)) for i in range(12)]
                for th in threads:
                    th.start()
                for th in threads:
                    th.join()

                self.assertEqual(errors, [])
                self.assertEqual(list(cfg_dir.glob("*.tmp")), [])
                data = config_manager.load_api_keys()
                self.assertEqual(data["gemini_api_key"], "KEY-TEST-1234567890")
                self.assertEqual(data["voice_name"], "Kore")
                for i in range(12):
                    self.assertEqual(data["plugin_config"][f"plug_{i}"]["token"], f"val_{i}")
                    self.assertEqual(data["plugins_enabled"][f"plug_{i}"], i % 2 == 0)

    def test_uzbek_sapi_speak_routes_to_vits_when_ready(self):
        with patch.object(uzbek_tts, "ready", return_value=True), \
             patch.object(uzbek_tts, "speak") as mock_speak, \
             patch("core.voice_style.load_voice_style", return_value={"speed": "normal", "dialect": "adabiy"}):
            ok = tutor_mod._sapi_speak("Assalomu alaykum", "uz", slow=True)
            self.assertTrue(ok)
            mock_speak.assert_called_once()
            spoken_word, _ev = mock_speak.call_args[0]
            self.assertEqual(spoken_word, "Assalomu alaykum")
            self.assertEqual(mock_speak.call_args[1]["style"]["speed"], "very_slow")


class Round5BackupAndI18nTests(unittest.TestCase):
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

    def test_backup_and_restore_merge_preserves_progress_and_validates(self):
        tutor = self.win._language_tutor
        tutor.add_vocab_entry("lucid", "ravshan, tushunarli", "lucid explanation", "")
        tutor.update_vocab_progress("lucid", mastered=True, rating="easy")
        tutor.add_vocab_entry("resilient", "bardoshli", "resilient learner", "re+sil")
        tutor.record_study_session(xp=25)
        tutor.state["mistake_log"] = [{
            "question": "Q1", "chosen": "A", "correct": "B", "lang": "en", "date": "2026-12-18",
        }]
        tutor_mod.save_state(tutor.state)

        backup = tutor.export_study_backup()
        self.assertEqual(backup["version"], 1)
        self.assertEqual(backup["app"], "TAI")

        # Local progress drops one word and lowers SRS mastery on another, then restores with merge
        tutor.delete_vocab_entry("resilient")
        for row in tutor.state["vocab_bank"]:
            if row["word"] == "lucid":
                row["mastered"] = False
                row["review_count"] = 0
        tutor.state["mistake_log"].append({
            "question": "Q2", "chosen": "C", "correct": "D", "lang": "en", "date": "2026-12-18",
        })
        tutor_mod.save_state(tutor.state)

        summary = tutor.import_study_backup(backup)
        self.assertGreaterEqual(summary["vocab_merged"], 2)
        by_word = {v["word"]: v for v in tutor.state["vocab_bank"]}
        self.assertIn("resilient", by_word)
        self.assertTrue(by_word["lucid"]["mastered"])
        self.assertGreaterEqual(by_word["lucid"]["review_count"], 1)
        questions = {m["question"] for m in tutor.state["mistake_log"]}
        self.assertEqual(questions, {"Q1", "Q2"})

        with self.assertRaises(ValueError):
            tutor.import_study_backup({"invalid": True})

    def test_study_report_quiz_and_hub_backup_buttons_translate_en_ru(self):
        tutor = self.win._language_tutor
        tutor.add_vocab_entry("pragmatic", "amaliy", "pragmatic decision", "pragma")
        for lang, report_hdr, quiz_suffix, bkp_lbl, rst_lbl in (
            ("en", "Personal Study Report", "Quiz", "💾 Backup", "♻️ Restore"),
            ("ru", "Личный учебный отчёт", "Тест", "💾 Бэкап", "♻️ Восстановить"),
        ):
            brave_i18n.set_language(lang)
            report = tutor.export_study_report_markdown()
            self.assertIn(report_hdr, report)
            self.assertIn("## 📊", report)

            with patch.object(self.win, "_show_quiz") as mock_quiz:
                tutor.launch_skill_quiz()
                mock_quiz.assert_called_once()
                self.assertIn(quiz_suffix, mock_quiz.call_args[0][0])

            hub = tutor_mod.AcademyHubDialog(tutor)
            try:
                btns = [b.text() for b in hub.findChildren(QPushButton)]
                self.assertIn(bkp_lbl, btns)
                self.assertIn(rst_lbl, btns)
            finally:
                hub.close()
                hub.deleteLater()


if __name__ == "__main__":
    unittest.main()
