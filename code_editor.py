#!/usr/bin/env python3
"""
PyNotepad++ Kod Editörü
"""

import sys
from PyQt6.QtWidgets import QWidget, QHBoxLayout, QPlainTextEdit
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QTextCursor, QTextCharFormat, QColor

from highlighter import SyntaxHighlighter
from line_numbers import LineNumberArea
from minimap import MinimapWidget
from autocomplete import CodeCompleter


class CodeEditor(QWidget):
    language_changed = pyqtSignal(str)
    text_modified = pyqtSignal(bool)

    def __init__(self, lang="python", patterns=None, themes=None, parent=None):
        super().__init__(parent)

        self._patterns = patterns or {}
        self._themes = themes or {}
        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(0)

        self._editor = QPlainTextEdit()
        font_name = "Consolas" if sys.platform == "win32" else "JetBrains Mono"
        self._editor.setFont(QFont(font_name, 12))
        self._editor.setTabStopDistance(4 * self._editor.fontMetrics().horizontalAdvance(' '))

        doc = self._editor.document()
        self._highlighter = SyntaxHighlighter(doc, lang, patterns)

        self._line_numbers = LineNumberArea(self._editor, themes)
        self._minimap = MinimapWidget(self._editor, themes)

        self._layout.addWidget(self._line_numbers)
        self._layout.addWidget(self._editor, stretch=1)
        self._layout.addWidget(self._minimap)

        doc.contentsChanged.connect(self._on_text_changed)
        self._editor.cursorPositionChanged.connect(self._on_cursor_moved)

        # Parantez eşleştirme
        self._matching_paren_format = QTextCharFormat()
        self._matching_paren_format.setBackground(QColor(255, 255, 0, 100))
        self._matching_paren_format.setFontUnderline(True)

        # Aktif satır vurgulama
        self._active_line_format = QTextCharFormat()
        self._active_line_format.setBackground(QColor(255, 255, 255, 20))

        # Otomatik tamamlama
        self._completer = CodeCompleter(self._editor, patterns or {})

    def set_language(self, lang: str):
        if hasattr(self, '_highlighter'):
            self._highlighter.set_language(lang)
        if hasattr(self, '_completer') and self._completer:
            self._completer.set_language(lang)
        self.language_changed.emit(lang)

    def set_theme(self, theme_name):
        self._line_numbers.set_theme(theme_name)
        self._minimap.set_theme(theme_name)
        if hasattr(self, '_completer') and self._completer:
            self._completer.set_theme(theme_name)

    @property
    def language(self):
        return self._highlighter._lang if hasattr(self, '_highlighter') else "text"

    def get_text(self):
        return self._editor.toPlainText()

    def set_text(self, text: str):
        self._editor.setPlainText(text)

    def clear(self):
        self._editor.clear()

    def _on_text_changed(self):
        self.text_modified.emit(True)

    def _on_cursor_moved(self):
        # Parantez eşleştirmesi
        self._highlight_matching_paren()
        # Aktif satır vurgulama
        self._highlight_active_line()

    def _highlight_active_line(self):
        try:
            # Tüm belgeyi al
            cursor = self._editor.textCursor()
            block = cursor.block()

            # Mevcut satırı vurgula
            theme = self._themes.get("dracula", {})
            selection = QPlainTextEdit.ExtraSelection()
            selection.format.setBackground(QColor(theme.get("active_line_bg", "#333333")))
            selection.format.setProperty(QTextCharFormat.Property.FullWidthSelection, True)
            selection.cursor = cursor
            selection.cursor.clearSelection()

            self._editor.setExtraSelections([selection])
        except Exception:
            pass

    def _highlight_matching_paren(self):
        try:
            # Mevcut vurguları temizle
            cursor = self._editor.textCursor()
            cursor.select(QTextCursor.SelectionMode.Document)
            fmt = QTextCharFormat()
            cursor.setCharFormat(fmt)

            # İmlecin pozisyonunu al
            cursor = self._editor.textCursor()
            pos = cursor.position()
            text = self._editor.toPlainText()

            if pos >= len(text):
                return

            char = text[pos]
            matching_char = None
            direction = 1

            if char in '([{':
                matching_char = {'(': ')', '[': ']', '{': '}'}[char]
            elif char in ')]}':
                matching_char = {'(': ')', '[': ']', '{': '}'}[char]
                direction = -1
            else:
                return

            # Eşleşen parantezi bul
            count = 1
            i = pos + direction
            while 0 <= i < len(text) and count > 0:
                if text[i] == char:
                    count += 1
                elif text[i] == matching_char:
                    count -= 1
                i += direction

            if count == 0:
                match_pos = i - direction
                # Vurgula
                cursor = self._editor.textCursor()
                cursor.setPosition(match_pos)
                cursor.movePosition(QTextCursor.MoveOperation.Right, QTextCursor.MoveMode.KeepAnchor)
                cursor.setCharFormat(self._matching_paren_format)
                # Orijinal parantezi de vurgula
                cursor.setPosition(pos)
                cursor.movePosition(QTextCursor.MoveOperation.Right, QTextCursor.MoveMode.KeepAnchor)
                cursor.setCharFormat(self._matching_paren_format)
        except Exception:
            pass


