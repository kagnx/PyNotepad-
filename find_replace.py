#!/usr/bin/env python3
"""
PyNotepad++ Bul / Değiştir Diyaloğu
"""

import re
from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel,
                            QLineEdit, QPushButton, QCheckBox, QListWidget,
                            QListWidgetItem)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QTextCursor


class FindReplaceDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Ara & Değiştir")
        self.setMinimumWidth(500)

        layout = QVBoxLayout(self)

        # Arama alanı
        find_row = QHBoxLayout()
        find_label = QLabel("Ara:")
        find_label.setFixedWidth(50)
        find_row.addWidget(find_label)
        self._find_edit = QLineEdit()
        self._find_edit.setPlaceholderText("Metin veya regex girin...")
        self._find_edit.returnPressed.connect(self._find_next)
        find_row.addWidget(self._find_edit, stretch=1)
        layout.addLayout(find_row)

        # Seçenekler
        options = QHBoxLayout()
        self._regex_check = QCheckBox("Regex")
        self._case_check = QCheckBox("Büyük/Küçük Harf Duyarlı")
        self._whole_word_check = QCheckBox("Tam Kelime")
        self._wrap_around = QCheckBox("Döngüde sarmala")
        self._dotall_check = QCheckBox(". yeni satırı da eşleştir (DOTALL)")

        self._wrap_around.setChecked(True)

        for chk in (self._regex_check, self._case_check, self._whole_word_check,
                    self._wrap_around, self._dotall_check):
            options.addWidget(chk)
        layout.addLayout(options)

        # Değiştir alanı
        replace_row = QHBoxLayout()
        replace_label = QLabel("Yeni:")
        replace_label.setFixedWidth(50)
        replace_row.addWidget(replace_label)
        self._replace_edit = QLineEdit()
        self._replace_edit.setPlaceholderText("Değiştirilecek metin...")
        replace_row.addWidget(self._replace_edit, stretch=1)
        layout.addLayout(replace_row)

        # Butonlar
        btn_layout = QHBoxLayout()
        self._find_next_btn = QPushButton("Sonraki")
        self._replace_one_btn = QPushButton("Değiştir")
        self._replace_all_btn = QPushButton("Tümünü Değiştir")
        self._close_btn = QPushButton("Kapat")

        for btn, handler in [
            (self._find_next_btn, self._find_next),
            (self._replace_one_btn, self.replace_one),
            (self._replace_all_btn, self.replace_all),
            (self._close_btn, self.close),
        ]:
            btn.clicked.connect(handler)

        btn_layout.addWidget(self._find_next_btn)
        btn_layout.addWidget(self._replace_one_btn)
        btn_layout.addWidget(self._replace_all_btn)
        btn_layout.addStretch()
        btn_layout.addWidget(self._close_btn)
        layout.addLayout(btn_layout)

        self._status_label = QLabel("")
        self._status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._status_label.setStyleSheet("color: gray;")
        layout.addWidget(self._status_label)

        self._editor = None

    def set_editor(self, editor):
        self._editor = editor

    @property
    def flags(self):
        f = re.MULTILINE
        if not self._case_check.isChecked():
            f |= re.IGNORECASE
        if self._dotall_check.isChecked():
            f |= re.DOTALL
        return f

    def _get_regex_pattern(self, text):
        if not text:
            return None

        try:
            if self._regex_check.isChecked():
                return re.compile(text, self.flags)
            else:
                escaped = re.escape(text)
                if self._whole_word_check.isChecked():
                    escaped = r'\b' + escaped + r'\b'
                return re.compile(escaped, self.flags)
        except re.error as e:
            self._status_label.setText(f"❌ Regex hatası: {e}")
            return None

    def _find_next(self):
        if not self._editor:
            return

        text = self._find_edit.text()
        if not text:
            return

        pattern = self._get_regex_pattern(text)
        if pattern is None:
            return

        editor_text = self._editor.toPlainText()
        cursor = self._editor.textCursor()

        start_pos = cursor.selectionEnd() if cursor.hasSelection() else cursor.position()

        match = pattern.search(editor_text, start_pos)

        if not match and start_pos > 0 and self._wrap_around.isChecked():
            match = pattern.search(editor_text, 0)
            if match:
                self._status_label.setText("⏪ Başa dönüldü")
            else:
                self._status_label.setText("❌ Eşleşme bulunamadı")
                return
        elif not match:
            self._status_label.setText("❌ Eşleşme bulunamadı")
            return

        tc = self._editor.textCursor()
        tc.setPosition(match.start())
        tc.setPosition(match.end(), QTextCursor.SelectionMode.KeepAnchor)
        self._editor.setTextCursor(tc)

        self._status_label.setText(f"✅ Bulundu: {match.group()}")

    def replace_one(self):
        cursor = self._editor.textCursor()
        if not cursor.hasSelection():
            return

        new_text = self._replace_edit.text()
        cursor.insertText(new_text)
        self._find_next()

    def replace_all(self):
        text = self._find_edit.text()
        if not text:
            return

        editor_text = self._editor.toPlainText()
        pattern = self._get_regex_pattern(text)

        if pattern is None:
            return

        replacement = self._replace_edit.text()
        new_text = pattern.sub(replacement, editor_text)

        count = len(pattern.findall(editor_text))
        self._editor.setPlainText(new_text)
        self._status_label.setText(f"✅ {count} eşleşme değiştirildi")
