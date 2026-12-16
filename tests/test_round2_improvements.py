"""Unit and UI regression tests for Round 2 improvements: XP goals, Mistake Bank, Dictation Studio, Exam Mic, Quote/Zoom/HTML Export, and Offline Diagnostics."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtWidgets import QApplication, QPushButton

import brave_chat
import brave_chat_tools
import brave_diagnostics
import brave_i18n
import brave_navigation
from brave_chat import MessageCard
from brave_language_tutor import (
    DICTATION_BANK,
    DictationDialog,
    ExamSimulationDialog,
    MistakeBankDialog,
    xp_rank_for,
)
from core import offline_voice, slash_commands, workspace_store
from ui import MainWindow


class Round2CoreTests(unittest.TestCase):
    def test_xp_ranks_and_dictation_bank_coverage(self):
        self.assertIn("Yangi", xp_rank_for(0))
        self.assertIn("Izlanuvchi", xp_rank_for(120))
        self.assertIn("Tilshunos", xp_rank_for(350))
        self.assertIn("Grand Master", xp_rank_for(3500))

        for code in ("en", "ru", "ar", "tr", "de", "ko", "fr", "es", "zh", "ja", "it", "uz", "default"):
            self.assertIn(code, DICTATION_BANK)
            self.assertGreaterEqual(len(DICTATION_BANK[code]), 3)

    def test_word_error_rate_unicode_apostrophes(self):
        self.assertEqual(offline_voice.word_error_rate("oʻqimoq g‘oya ma’lumot", "o'qimoq g'oya ma'lumot"), 0.0)

    def test_html_export_escapes_script_and_renders_cards(self):
        html_doc = brave_chat_tools.export_html(
            [("user", "<script>alert(1)</script>", "10:00"), ("assistant", "Salom!\nIkkinchi qator", "10:01")],
            assistant_name="TAI",
        )
        self.assertIn("<!doctype html>", html_doc)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", html_doc)
        self.assertNotIn("<script>alert(1)</script>", html_doc)
        self.assertIn("TAI", html_doc)
        self.assertIn("Ikkinchi qator", html_doc)

    def test_round2_slash_commands_navigation_and_i18n(self):
        for cmd in ("dictation", "mistakes"):
            self.assertIn(cmd, slash_commands.INDEX)
            row = slash_commands.INDEX[cmd]
            self.assertEqual(row.action, cmd)
            self.assertNotEqual(brave_i18n.translate(row.description, "en"), row.description)
            self.assertNotEqual(brave_i18n.translate(row.description, "ru"), row.description)

        for alias, expected in (("diktant", "dictation"), ("xatolar", "mistakes")):
            parsed_cmd, _, _ = slash_commands.parse("/" + alias)
            self.assertEqual(parsed_cmd.name, expected)

        self.assertIn("tutor-dictation", [e.key for e in brave_navigation.search_entries(brave_navigation.ACTIONS, "diktant")])
        self.assertIn("tutor-mistakes", [e.key for e in brave_navigation.search_entries(brave_navigation.ACTIONS, "xatolar")])


class Round2UITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._app = QApplication.instance() or QApplication([])

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._patch = patch.object(workspace_store, "directory", return_value=Path(self._tmp.name))
        self._patch.start()
        brave_chat.adjust_chat_font(None, None)
        self.win = MainWindow(Path(__file__).resolve().parents[1] / "face.png")

    def tearDown(self):
        brave_chat.adjust_chat_font(None, None)
        self.win.close()
        self._patch.stop()
        self._tmp.cleanup()

    def test_xp_goals_mistake_bank_and_study_report(self):
        tutor = self.win._language_tutor
        tutor.set_daily_xp_goal(80)
        tutor.record_study_session(xp=25)
        tutor.record_study_session(xp=30)
        stats = tutor.get_streak_stats()
        self.assertEqual(stats["daily_goal"], 80)
        self.assertGreaterEqual(stats["daily_xp"], 55)
        self.assertGreaterEqual(stats["total_xp"], 55)
        self.assertTrue(stats["rank"])

        # Seed mistakes and test MistakeBankDialog + launch_mistake_quiz
        tutor.state["mistake_log"] = [
            {"question": "He ___ to school yesterday.", "chosen": "go", "correct": "went", "lang": "en", "date": "2026-12-12"},
            {"question": "She has ___ there since 2020.", "chosen": "live", "correct": "lived", "lang": "en", "date": "2026-12-12"},
        ]
        self.assertEqual(len(tutor.active_mistakes()), 2)

        report = tutor.export_study_report_markdown()
        self.assertIn("Xatolar Daftari", report)
        self.assertIn("went", report)
        self.assertIn("XP", report)

        mb = MistakeBankDialog(tutor, self.win)
        self.assertTrue(mb.retry_quiz_btn.isEnabled())
        mb._mark_mastered("He ___ to school yesterday.")
        self.assertEqual(len(tutor.active_mistakes()), 1)
        mb.close()

        self.assertTrue(tutor.launch_mistake_quiz())
        self.assertEqual(tutor.clear_mistakes(), 1)
        self.assertEqual(len(tutor.active_mistakes()), 0)

    def test_dictation_dialog_grading_xp_and_vocab_save(self):
        tutor = self.win._language_tutor
        tutor.apply_state({"target_language": "en"})
        dlg = DictationDialog(tutor, self.win)
        sentence, _ = dlg.current_item()
        dlg.input_edit.setPlainText(sentence)
        res = dlg.check_dictation()
        self.assertIsNotNone(res)
        self.assertEqual(res["accuracy"], 100.0)
        self.assertFalse(dlg.diff_lbl.isHidden())
        self.assertTrue(dlg.save_current_phrase())
        dlg.next_sentence()
        self.assertEqual(dlg.counter_lbl.text().split()[0], "2")
        dlg.close()

    def test_exam_simulator_speaking_mic_visibility_and_transcript(self):
        tutor = self.win._language_tutor
        dlg = ExamSimulationDialog(tutor, self.win)
        dlg.set_mode("speaking")
        self.assertFalse(dlg.mic_btn.isHidden())
        dlg._on_mic_transcribed(1, "I learned Python to automate tasks.", "")
        self.assertIn("I learned Python", dlg.answer_edit.toPlainText())
        dlg.set_mode("writing")
        self.assertTrue(dlg.mic_btn.isHidden())
        dlg.close()

    def test_chat_quote_font_zoom_html_export_and_diagnostics_copy(self):
        card = MessageCard("ai", "Grammar tip: always check subject-verb agreement.", "11:00", "TAI", self.win)
        q_btns = [b for b in card.findChildren(QPushButton) if b.objectName() == "BraveQuoteAnswer"]
        self.assertEqual(len(q_btns), 1)
        card.quote_answer("Grammar tip: always check subject-verb agreement.")
        self.assertTrue(self.win._input.text().startswith("> Grammar tip:"))
        card.close()

        self.assertEqual(brave_chat.adjust_chat_font(self.win, +2), 12)
        self.assertEqual(brave_chat.adjust_chat_font(self.win, +10), 16)
        self.assertEqual(brave_chat.adjust_chat_font(self.win, -20), 8)
        self.assertEqual(brave_chat.adjust_chat_font(self.win, None), 10)

        # HTML export through export_chat
        self.win._log.append_log("You: HTML eksport testi")
        self.win._log.append_log("TAI: Muvaffaqiyatli!")
        dest = Path(self._tmp.name) / "study_notes.html"
        with patch("brave_chat_tools.QFileDialog.getSaveFileName", return_value=(str(dest), "HTML (*.html)")):
            brave_chat_tools.export_chat(self.win)
        html_out = dest.read_text(encoding="utf-8")
        self.assertIn("<!doctype html>", html_out)
        self.assertIn("HTML eksport testi", html_out)

        # Offline diagnostics include VITS and Voice profile without touching network/audio
        net_probe, audio_probe = Mock(), Mock()
        with patch("core.ollama_chat.OllamaClient.verify", return_value=None):
            rows = brave_diagnostics.collect_checks({"provider": "ollama"}, net_probe, audio_probe)
        net_probe.assert_not_called()
        audio_probe.assert_not_called()
        names = [r[0] for r in rows]
        self.assertIn("O‘zbekcha AI ovozi (VITS)", names)
        self.assertIn("Ovoz va sheva profili", names)

        diag = brave_diagnostics.DiagnosticsDialog(self.win)
        diag.present(rows)
        copied = diag.copy_report()
        self.assertIn("Ollama", copied)
        self.assertEqual(QApplication.clipboard().text(), copied)
        diag.close()


if __name__ == "__main__":
    unittest.main()
