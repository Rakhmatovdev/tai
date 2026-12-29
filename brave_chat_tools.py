"""Local chat export (Markdown & print-ready HTML) and keyboard reference; no network access."""
from datetime import datetime
import html as _html
from pathlib import Path
from PyQt6.QtWidgets import QDialog,QVBoxLayout,QGridLayout,QLabel,QPushButton,QFileDialog
from brave_i18n import language as _i18n_lang, translate as t

def markdown(messages, assistant_name='Brave'):
    title = assistant_name or 'Brave'
    rows=[f'# {title}','']
    for role,body,stamp in messages:
        rows.extend(['## '+(t('Siz') if role=='user' else title)+' · '+stamp,'',body,''])
    return '\n'.join(rows)

def export_html(messages, assistant_name='TAI'):
    """Build a self-contained, XSS-safe printable HTML study transcript."""
    title = _html.escape(assistant_name or 'TAI')
    cards = []
    for role, body, stamp in messages:
        is_user = role == 'user'
        speaker = _html.escape(t('Siz') if is_user else (assistant_name or 'TAI'))
        safe_stamp = _html.escape(str(stamp or ''))
        safe_body = _html.escape(str(body or '')).replace('\n', '<br>')
        cls = 'msg user' if is_user else 'msg ai'
        cards.append(
            f'<article class="{cls}"><header><strong>{speaker}</strong><span>{safe_stamp}</span></header>'
            f'<div class="body">{safe_body}</div></article>'
        )
    return (
        f'<!doctype html><html lang="{_html.escape(_i18n_lang() or "uz")}"><head><meta charset="utf-8">'
        f'<title>{title} — {_html.escape(t("Suhbat"))}</title>'
        '<style>body{font-family:"Segoe UI",system-ui,sans-serif;max-width:820px;margin:28px auto;padding:0 18px;'
        'background:#f7f5f2;color:#1f232b;line-height:1.55;}h1{font-size:22px;margin-bottom:18px;}'
        '.msg{background:#fff;border:1px solid #ddd8d0;border-radius:12px;padding:14px 16px;margin-bottom:12px;}'
        '.msg.user{background:#f1ece4;border-color:#d4c8b8;}header{display:flex;justify-content:space-between;'
        'font-size:13px;color:#5c616d;margin-bottom:8px;}strong{color:#b64e22;}.msg.user strong{color:#1f232b;}'
        '.body{font-size:14px;word-wrap:break-word;}@media print{body{background:#fff;}}</style></head>'
        f'<body><h1>{title}</h1>' + ''.join(cards) + '</body></html>'
    )

def export_chat(win):
    messages=win._features.store.messages(win._features.chat_id)
    if not messages:
        win._log.append_log(t('SYS: Eksport qilish uchun suhbat hali yo‘q.'))
        return
    asst = getattr(win, '_assistant_name', 'Brave') or 'Brave'
    path, selected_filter = QFileDialog.getSaveFileName(
        win, t('Suhbatni eksport qilish'),
        f'{asst}-{datetime.now().strftime("%Y-%m-%d")}.md',
        'Markdown (*.md);;HTML (*.html)',
    )
    if not path:return
    target=Path(path)
    is_html = target.suffix.lower() in ('.html', '.htm') or ('HTML' in (selected_filter or '') and not target.suffix)
    if not target.suffix:
        target=target.with_suffix('.html' if is_html else '.md')
    import uuid
    temporary=target.with_name(target.name+'.'+uuid.uuid4().hex+'.tmp')
    try:
        payload = export_html(messages, asst) if is_html else markdown(messages, asst)
        temporary.write_text(payload,encoding='utf-8');temporary.replace(target)
        win._log.append_log(t('SYS: Suhbat faylga saqlandi.'))
    except OSError:
        win._log.append_log(t('ERR: Faylni saqlab bo‘lmadi. Boshqa joy tanlang.'))
    finally:
        if temporary.exists():temporary.unlink()

def shortcut_help(win):
    from brave_control_center import style_dialog
    dialog=QDialog(win);style=style_dialog(dialog,'Klaviatura yordami');dialog.resize(520,480)
    layout=QVBoxLayout(dialog);layout.addWidget(QLabel(t('Brave bilan tezroq ishlang')))
    grid=QGridLayout();layout.addLayout(grid)
    for row,(key,action) in enumerate([
        ('Ctrl+K','Tezkor qidiruv'),('Ctrl+F','Suhbat ichida qidirish'),('Ctrl+Shift+F','Fokus rejimi'),
        ('Ctrl+= / - / 0','Matnni kattalashtirish / kichraytirish'),('Enter','Xabar yuborish'),
        ('Shift+Enter','Yangi qator'),('Esc','Javobni to‘xtatish'),('Ctrl+L','Xabar maydoniga o‘tish'),
        ('Ctrl+Shift+E','Suhbatni eksport qilish'),('Ctrl+Alt+F8','Mini oyna'),('Ctrl+,','Sozlamalar'),
        ('F4','Mikrofonni yoqish / o‘chirish'),('F11','To‘liq ekran'),('F1','Klaviatura yordami'),
    ]):
        grid.addWidget(QLabel(key),row,0);grid.addWidget(QLabel(t(action)),row,1)
    slash_hint = QLabel("Slash: /tutor · /dialect · /exam · /dictation · /mistakes · /flashcards · /vocab · /help")
    slash_hint.setWordWrap(True)
    layout.addWidget(slash_hint)
    note=QLabel(t('Mini oyna tugmasi tizim bo‘ylab ishlaydi; qolgan tugmalar Brave oynasida ishlaydi.'));note.setWordWrap(True);layout.addWidget(note)
    close=QPushButton(t('Yopish'));close.setStyleSheet(style);close.clicked.connect(dialog.accept);layout.addWidget(close)
    dialog.exec()
