"""Comprehensive regression tests for TAI full improvements across TTS, dialects, SM-2, Exam Simulator, slash commands, and UI."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtWidgets import QApplication, QPushButton

import brave_i18n
import brave_navigation
from brave_chat import MessageCard, _extract_code_blocks
from brave_language_tutor import ExamSimulationDialog, load_state
from brave_voice_dialect import VoiceDialectDialog, score_pronunciation
from core import slash_commands, uzbek_tts, workspace_store
from core.voice_style import apply_uzbek_dialect_text, transform_waveform
from ui import MainWindow


class FullImprovementsCoreTests(unittest.TestCase):
    def test_uzbek_tts_decimals_ordinals_and_symbols(self):
        dec = uzbek_tts.plain_text("Natija 7.5 ball va 0.70× tezlik.")
        self.assertIn("yetti butun besh", dec)
        self.assertIn("nol butun yetmish barobar", dec)
        # Decimal point must not split sentence into multiple TTS chunks
        chunks = list(uzbek_tts.text_chunks("Natija 7.5 ball"))
        self.assertEqual(len(chunks), 1)

        ord_txt = uzbek_tts.plain_text("1-savol, 2-qism, 6-dars va 2026-yil")
        self.assertIn("birinchi savol", ord_txt)
        self.assertIn("ikkinchi qism", ord_txt)
        self.assertIn("oltinchi dars", ord_txt)
        self.assertIn("ikki ming yigirma olti yil", ord_txt)

    def test_dialect_regex_fixes_idempotency_and_vectorized_wsola(self):
        # Fixed Qashqadaryo consonant-stem rule
        qash = apply_uzbek_dialect_text("U yozyapti va men borayapman, u ishlayapti.", "qashqadaryo_surxon")
        self.assertIn("yozayapti", qash)
        self.assertNotIn("ishlaayapti", qash)

        # Idempotent Fargona rule
        once = apply_uzbek_dialect_text("Keling, yaxshimisiz?", "fargona")
        twice = apply_uzbek_dialect_text(once, "fargona")
        self.assertEqual(once, twice)
        self.assertIn("keling-da", once.lower())

        # Enriched Xorazm forms
        xor = apply_uzbek_dialect_text("Qayerda kelyapman?", "xorazm")
        self.assertIn("Nerda", xor)
        self.assertIn("galyabman", xor)

        # Vectorized WSOLA stability on short and normal buffers
        sr = 16000
        t = np.linspace(0, 0.5, sr // 2, endpoint=False, dtype=np.float32)
        wave = (0.4 * np.sin(2 * np.pi * 200 * t)).astype(np.float32)
        out_slow = transform_waveform(wave, sr, {"gender": "male", "emotion": "gentle", "speed": "very_slow"})
        out_fast = transform_waveform(wave, sr, {"gender": "female", "emotion": "strict", "speed": "very_fast"})
        self.assertTrue(np.isfinite(out_slow).all())
        self.assertTrue(np.isfinite(out_fast).all())
        self.assertGreater(out_slow.size, wave.size)
        self.assertLess(out_fast.size, wave.size)

    def test_cross_script_and_near_phonetic_pronunciation_scorer(self):
        cross = score_pronunciation("Assalomu alaykum, yaxshimisiz!", "Ассалому алайкум, яхшимисиз!")
        self.assertEqual(cross["accuracy"], 100.0)
        self.assertEqual(cross["grade"], "A+")
        self.assertEqual(cross["missed"], [])
        self.assertIn("#85ccae", cross["html_diff"])

        near = score_pronunciation("hamma yaxshi o‘qimoqda", "xamma yahshi oqimoqda")
        self.assertGreater(near["accuracy"], 55.0)
        self.assertTrue(len(near["near"]) >= 1)
        self.assertIn("#f5b783", near["html_diff"])

    def test_new_slash_commands_aliases_navigation_and_i18n(self):
        for cmd in ("tutor", "dialect", "vocab", "flashcards", "exam"):
            self.assertIn(cmd, slash_commands.INDEX)
            row = slash_commands.INDEX[cmd]
            self.assertEqual(row.action, cmd)
            self.assertNotEqual(brave_i18n.translate(row.description, "en"), row.description)
            self.assertNotEqual(brave_i18n.translate(row.description, "ru"), row.description)

        for alias, expected in (
            ("ustoz", "tutor"),
            ("sheva", "dialect"),
            ("lugat", "vocab"),
            ("kartochka", "flashcards"),
            ("imtihon", "exam"),
        ):
            parsed_cmd, _, _ = slash_commands.parse("/" + alias)
            self.assertEqual(parsed_cmd.name, expected)

        hits = [e.key for e in brave_navigation.search_entries(brave_navigation.ACTIONS, "imtihon taymer")]
        self.assertIn("tutor-exam", hits)


class FullImprovementsUITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._app = QApplication.instance() or QApplication([])

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._patch = patch.object(workspace_store, "directory", return_value=Path(self._tmp.name))
        self._patch.start()
        self.win = MainWindow(Path(__file__).resolve().parents[1] / "face.png")

    def tearDown(self):
        self.win.close()
        self._patch.stop()
        self._tmp.cleanup()

    def test_sm2_spaced_repetition_persistence_and_due_ordering(self):
        tutor = self.win._language_tutor
        tutor.state["vocab_bank"] = []
        tutor.add_vocab_entry("resilient", "bardoshli")
        tutor.add_vocab_entry("ubiquitous", "hamma yerda bor")

        tutor.update_vocab_progress("resilient", mastered=True, rating="easy")
        tutor.update_vocab_progress("ubiquitous", mastered=False, rating="hard")

        reloaded = load_state()
        by_word = {v["word"]: v for v in reloaded["vocab_bank"]}
        self.assertGreaterEqual(by_word["resilient"]["interval_days"], 3)
        self.assertGreater(by_word["resilient"]["ease"], 2.5)
        self.assertEqual(by_word["ubiquitous"]["interval_days"], 0)
        self.assertLess(by_word["ubiquitous"]["ease"], 2.5)

        due = tutor.due_vocab_items("en")
        self.assertEqual(due[0]["word"], "ubiquitous")

    def test_exam_simulator_modes_word_count_and_submission(self):
        tutor = self.win._language_tutor
        dlg = ExamSimulationDialog(tutor, self.win)
        dlg.set_mode("writing")
        self.assertEqual(dlg.mode, "writing")
        self.assertEqual(dlg.target_words, 250)

        dlg.answer_edit.setPlainText("This is a sample academic essay response with clear structure.")
        self.assertIn("10 / 250", dlg.word_lbl.text())

        dlg.submit_for_grading()
        self.assertEqual(tutor.state["active_skill"], "writing")
        self.assertIn("WRITING MOCK EXAM", self.win._input.text())
        self.assertIn("sample academic essay", self.win._input.text())

    def test_voice_studio_presets_and_message_card_code_copy_and_speak_toggle(self):
        dlg = VoiceDialectDialog(self.win)
        dlg._set_twister_text()
        self.assertTrue(len(dlg.preview_input.toPlainText()) > 20)
        dlg._set_academic_text()
        self.assertTrue(len(dlg.preview_input.toPlainText()) > 20)
        dlg.spoken_input.setText(dlg.preview_input.toPlainText())
        dlg._evaluate_pronunciation()
        self.assertFalse(dlg.diff_lbl.isHidden())
        dlg.close()

        md = "Here is Python:\n```python\nprint('hello')\n```\nDone."
        self.assertEqual(_extract_code_blocks(md), "print('hello')")
        card = MessageCard("ai", md, "09:00", "TAI", self.win)
        code_btns = [b for b in card.findChildren(QPushButton) if b.objectName() == "BraveCopyCode"]
        self.assertEqual(len(code_btns), 1)
        card.copy_code_blocks(code_btns[0], md)
        self.assertEqual(QApplication.clipboard().text(), "print('hello')")

        speak_btns = [b for b in card.findChildren(QPushButton) if b.objectName() == "BraveSpeakAnswer"]
        with patch.object(self.win, "_local_voice", create=True) as mock_voice:
            mock_voice.speaking = False
            card.speak_answer(speak_btns[0], "Salom dunyo", slow=False)
            self.assertEqual(speak_btns[0].text(), "⏹ To‘xtatish")
            mock_voice.speaking = True
            card.speak_answer(speak_btns[0], "Salom dunyo", slow=False)
            mock_voice.cancel.assert_called_once()
            self.assertEqual(speak_btns[0].text(), "🔊 O‘qish")
        card.close()


if __name__ == "__main__":
    unittest.main()
