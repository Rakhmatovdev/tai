"""Regression and unit tests for Round 3 architectural, UI, security, and i18n fixes."""
import base64
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtWidgets import QApplication

import brave_chat
import brave_i18n
import brave_language_tutor as tutor_mod
import ui
from actions import dev_agent, open_app
from core import tutor_content, workspace_store
from dashboard import server as dash_server
from memory import config_manager


class Round3CoreAndSecurityTests(unittest.TestCase):
    def test_tutor_content_extraction_and_reexports(self):
        self.assertIs(tutor_mod.PROFESSOR_STARTER_VOCAB, tutor_content.PROFESSOR_STARTER_VOCAB)
        self.assertIs(tutor_mod.LANGUAGE_LINGUISTIC_GUIDES, tutor_content.LANGUAGE_LINGUISTIC_GUIDES)
        self.assertIs(tutor_mod.LANGUAGE_GRAMMAR_CHEATSHEETS, tutor_content.LANGUAGE_GRAMMAR_CHEATSHEETS)
        self.assertIs(tutor_mod.PROFESSOR_QUIZ_BANK, tutor_content.PROFESSOR_QUIZ_BANK)
        self.assertIs(tutor_mod.EXAM_SIMULATION_PROMPTS, tutor_content.EXAM_SIMULATION_PROMPTS)
        self.assertIs(tutor_mod.DICTATION_BANK, tutor_content.DICTATION_BANK)

    def test_expanded_vocab_and_mistake_caps_persist(self):
        self.assertEqual(tutor_mod.MAX_VOCAB_BANK, 1000)
        self.assertEqual(tutor_mod.MAX_MISTAKE_LOG, 200)
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(workspace_store, 'directory', return_value=Path(tmp)):
                vocab = [
                    {'word': f'word_{i}', 'meaning': f'meaning_{i}', 'lang': 'en'}
                    for i in range(250)
                ]
                mistakes = [
                    {'question': f'Q{i}', 'chosen': 'A', 'correct': 'B', 'lang': 'en', 'date': '2026-01-01'}
                    for i in range(80)
                ]
                tutor_mod.save_state({
                    'target_language': 'en',
                    'vocab_bank': vocab,
                    'mistake_log': mistakes,
                })
                loaded = tutor_mod.load_state()
                self.assertEqual(len(loaded['vocab_bank']), 250)
                self.assertEqual(len(loaded['mistake_log']), 80)

    def test_open_app_windows_avoids_shell_true_and_rejects_unsafe_uris(self):
        with patch.object(open_app.shutil, 'which', return_value=r'C:\Windows\System32\notepad.exe'), \
             patch.object(open_app.subprocess, 'Popen') as mock_popen, \
             patch.object(open_app.time, 'sleep'):
            self.assertTrue(open_app._launch_windows('notepad'))
            mock_popen.assert_called_once()
            args, kwargs = mock_popen.call_args
            self.assertEqual(args[0], [r'C:\Windows\System32\notepad.exe'])
            self.assertNotIn('shell', kwargs)

        with patch.object(open_app.shutil, 'which', return_value=None), \
             patch.object(open_app.os, 'startfile', create=True) as mock_startfile, \
             patch.object(open_app.time, 'sleep'):
            self.assertTrue(open_app._launch_windows('ms-settings:sound'))
            mock_startfile.assert_called_once_with('ms-settings:sound')

        with patch.object(open_app.shutil, 'which', return_value=None), \
             patch.object(open_app.os, 'startfile', create=True) as mock_startfile:
            self.assertFalse(open_app._launch_windows('ms-settings:sound&calc.exe'))
            mock_startfile.assert_not_called()

    def test_dev_agent_open_vscode_avoids_shell_true(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(dev_agent.shutil, 'which', return_value=r'C:\VSCode\bin\code.cmd'), \
                 patch.object(dev_agent.subprocess, 'Popen') as mock_popen, \
                 patch.object(dev_agent.time, 'sleep'):
                self.assertTrue(dev_agent._open_vscode(Path(tmp)))
                mock_popen.assert_called_once()
                args, kwargs = mock_popen.call_args
                self.assertEqual(args[0], [r'C:\VSCode\bin\code.cmd', tmp])
                self.assertNotIn('shell', kwargs)

    def test_dashboard_crypto_roundtrip_and_uploads_dir(self):
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.primitives import padding as sym_pad

        aes_key = dash_server._derive_key('SESSION-KEY-123')
        self.assertEqual(len(aes_key), 32)
        iv = b'0123456789ABCDEF'
        plaintext = 'Salom TAI Dashboard №1!'
        padder = sym_pad.PKCS7(128).padder()
        padded = padder.update(plaintext.encode('utf-8')) + padder.finalize()
        enc = Cipher(algorithms.AES(aes_key), modes.CBC(iv)).encryptor()
        ct = enc.update(padded) + enc.finalize()
        enc_b64 = base64.b64encode(iv + ct).decode('ascii')
        self.assertEqual(dash_server._decrypt_cbc(aes_key, enc_b64), plaintext)

        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(dash_server.Path, 'home', return_value=Path(tmp)), \
                 patch.object(dash_server, 'BASE_DIR', Path(tmp)):
                uploads = dash_server._make_uploads_dir()
                self.assertTrue(uploads.is_dir())


class Round3UiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        cls.temp = tempfile.TemporaryDirectory()
        cls.config = Path(cls.temp.name) / 'settings.json'
        cls.patches = [
            patch.object(ui, 'API_FILE', cls.config),
            patch.object(config_manager, 'CONFIG_FILE', cls.config),
            patch.object(workspace_store, 'directory', return_value=Path(cls.temp.name)),
            patch.object(ui.MainWindow, '_check_config', return_value=True),
            patch.object(ui.MainWindow, '_check_autostart', return_value=False),
        ]
        for p in cls.patches:
            p.start()
        cls.win = ui.MainWindow('')
        cls.win.show()
        cls.app.processEvents()

    @classmethod
    def tearDownClass(cls):
        brave_i18n.set_language('uz')
        brave_chat.set_chat_font(10)
        cls.win.close()
        cls.win.deleteLater()
        cls.app.processEvents()
        for p in reversed(cls.patches):
            p.stop()
        cls.temp.cleanup()

    def setUp(self):
        brave_i18n.set_language('uz')
        brave_chat.set_chat_font(10)
        self.win._layout_state.timer.stop()
        self.win._layout_state.ready = False

    def test_academy_hub_daily_xp_goal_selector_updates_and_persists(self):
        dlg = tutor_mod.AcademyHubDialog(self.win._language_tutor)
        try:
            idx_120 = dlg.goal_combo.findData(120)
            self.assertGreaterEqual(idx_120, 0)
            dlg.goal_combo.setCurrentIndex(idx_120)
            self.app.processEvents()
            self.assertEqual(dlg.xp_bar.maximum(), 120)
            self.assertIn('/ 120 XP', dlg.xp_lbl.text())
            self.assertEqual(self.win._language_tutor.get_streak_stats()['daily_goal'], 120)
        finally:
            dlg.close()
            dlg.deleteLater()

    def test_dictation_warns_when_sapi_voice_missing(self):
        dlg = tutor_mod.DictationDialog(self.win._language_tutor)
        try:
            with patch.object(tutor_mod, 'sapi_voice_available', return_value=False), \
                 patch.object(self.win._language_tutor, 'speak_word') as mock_speak:
                dlg.play_current(slow=False)
                mock_speak.assert_called_once()
                self.assertIn('ovoz paketi topilmadi', dlg.feedback_lbl.text())
        finally:
            dlg.close()
            dlg.deleteLater()

    def test_tutor_dialogs_translate_to_english_and_russian(self):
        for lang, expected_exam, expected_dict_btn, expected_hub_btn in (
            ('en', 'Submit for Examiner Grading', 'Check Dictation', 'Add Word'),
            ('ru', 'Отправить на проверку экзаменатору', 'Проверить диктант', 'Добавить слово'),
        ):
            brave_i18n.set_language(lang)
            exam = tutor_mod.ExamSimulationDialog(self.win._language_tutor)
            dict_dlg = tutor_mod.DictationDialog(self.win._language_tutor)
            hub = tutor_mod.AcademyHubDialog(self.win._language_tutor)
            mist = tutor_mod.MistakeBankDialog(self.win._language_tutor)
            flash = tutor_mod.FlashcardDialog(self.win._language_tutor)
            gram = tutor_mod.GrammarFormulaDialog(self.win._language_tutor)
            try:
                self.assertIn(expected_exam, exam.submit_btn.text())
                self.assertIn(expected_dict_btn, dict_dlg.check_btn.text())
                self.assertIn(expected_hub_btn, ' '.join(b.text() for b in hub.findChildren(type(exam.submit_btn))))
                self.assertNotIn('Xatolar Daftari', mist.windowTitle())
                self.assertNotIn('OLD TOMON', flash.side_badge.text())
                self.assertNotIn('Oltin Formulalar', gram.windowTitle())
            finally:
                for d in (exam, dict_dlg, hub, mist, flash, gram):
                    d.close()
                    d.deleteLater()

    def test_chat_font_size_persists_in_layout_state_and_honors_remember_flag(self):
        self.win._layout_state.set_remember(True)
        self.win._layout_state.ready = True
        brave_chat.adjust_chat_font(self.win, +2)
        self.assertEqual(brave_chat.chat_font_size(), 12)
        self.assertTrue(self.win._layout_state.flush(force=True))

        saved = json.loads((Path(self.temp.name) / 'ui-layout.json').read_text(encoding='utf-8'))
        self.assertEqual(saved.get('chat_font_size'), 12)

        brave_chat.set_chat_font(10)
        restarted = ui.MainWindow('')
        try:
            restarted.show()
            self.app.processEvents()
            self.assertEqual(brave_chat.chat_font_size(), 12)

            restarted._layout_state.set_remember(False)
            data = json.loads((Path(self.temp.name) / 'ui-layout.json').read_text(encoding='utf-8'))
            self.assertEqual(data, {'version': 1, 'remember': False})
        finally:
            restarted.close()
            restarted.deleteLater()
            self.app.processEvents()


if __name__ == '__main__':
    unittest.main()
