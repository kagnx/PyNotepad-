#!/usr/bin/env python3
"""
PyNotepad++ Regex Test Aracı
"""

import re
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                            QLineEdit, QPushButton, QCheckBox, QTextEdit,
                            QListWidget, QListWidgetItem)
from PyQt6.QtCore import Qt


class RegexTestWidget(QWidget):
    def __init__(self, themes=None, parent=None):
        super().__init__(parent)

        self._themes = themes or {}
        layout = QVBoxLayout(self)
        self._layout = layout

        title = QLabel("🔍 Regex Test Aracı")
        title.setStyleSheet(f"font-weight: bold; font-size: 13px; padding: 4px;")
        self._layout.addWidget(title)

        # Pattern girişi + flags
        pattern_row = QHBoxLayout()
        pattern_label = QLabel("Pattern:")
        pattern_label.setFixedWidth(60)
        pattern_row.addWidget(pattern_label)
        self._pattern_edit = QLineEdit()
        self._pattern_edit.setPlaceholderText(r"\d{3}-\d{2}-\d{4}")
        pattern_row.addWidget(self._pattern_edit, stretch=1)

        flags_group = QHBoxLayout()
        self._re_multiline = QCheckBox("M")
        self._re_dotall = QCheckBox("S")
        self._re_ignore_case = QCheckBox("I")
        flags_label = QLabel("Flags:")
        flags_label.setFixedWidth(40)
        flags_group.addWidget(flags_label)
        flags_group.addWidget(self._re_multiline)
        flags_group.addWidget(self._re_dotall)
        flags_group.addWidget(self._re_ignore_case)
        pattern_row.addLayout(flags_group)

        self._test_btn = QPushButton("Test Et")
        pattern_row.addWidget(self._test_btn)
        self._layout.addLayout(pattern_row)

        # Test metni
        text_row = QHBoxLayout()
        test_label = QLabel("Test Metni:")
        test_label.setFixedWidth(70)
        text_row.addWidget(test_label)
        info_label = QLabel("(çok satırlı desteklenir)")
        info_label.setFixedWidth(120)
        text_row.addWidget(info_label, alignment=Qt.AlignmentFlag.AlignRight)
        self._layout.addLayout(text_row)

        self._text_edit = QTextEdit()
        self._text_edit.setPlaceholderText("Regex'i test etmek istediğiniz metni buraya yazın...")
        self._text_edit.setMaximumHeight(120)
        self._layout.addWidget(self._text_edit)

        # Sonuçlar
        results_row = QHBoxLayout()
        results_label = QLabel("Eşleşmeler:")
        results_label.setFixedWidth(80)
        results_row.addWidget(results_label)
        self._results_list = QListWidget()
        results_row.addWidget(self._results_list, stretch=1)
        self._layout.addLayout(results_row)

        # Özet
        self._summary_label = QLabel("")
        self._summary_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._layout.addWidget(self._summary_label)

        self._test_btn.clicked.connect(self._test_regex)
        self._pattern_edit.returnPressed.connect(self._test_regex)

    def _get_flags(self):
        flags = 0
        if self._re_multiline.isChecked():
            flags |= re.MULTILINE
        if self._re_dotall.isChecked():
            flags |= re.DOTALL
        if self._re_ignore_case.isChecked():
            flags |= re.IGNORECASE
        return flags

    def _test_regex(self):
        pattern_text = self._pattern_edit.text().strip()
        if not pattern_text:
            self._summary_label.setText("⚠️ Pattern boş bırakılamaz.")
            return

        try:
            compiled = re.compile(pattern_text, self._get_flags())
        except re.error as e:
            self._results_list.clear()
            self._summary_label.setText(f"❌ Regex hatası: {e}")
            return

        test_text = self._text_edit.toPlainText()

        matches = list(compiled.finditer(test_text))

        self._results_list.clear()
        for match in matches[:100]:
            groups_str = str(match.groups()) if match.groups() else ""
            item = QListWidgetItem(
                f"Satır {test_text[:match.start()].count(chr(10))+1}: '{match.group()}' "
                f"(konum: {match.start()}-{match.end()}, gruplar: {groups_str})"
            )
            self._results_list.addItem(item)

        if len(matches) > 100:
            item = QListWidgetItem(f"... ve {len(matches)-100} eşleşme daha (toplam: {len(matches)})")
            self._results_list.addItem(item)

        if matches:
            self._summary_label.setText(f"✅ {len(matches)} eşleşme bulundu.")
        else:
            self._summary_label.setText("❌ Eşleşme bulunamadı.")
