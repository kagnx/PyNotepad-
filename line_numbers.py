#!/usr/bin/env python3
"""
PyNotepad++ Satır Numaraları Widget'ı
"""

from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt, QRect
from PyQt6.QtGui import QPainter, QColor, QFont


class LineNumberArea(QWidget):
    def __init__(self, editor, themes=None, parent=None):
        super().__init__(parent)
        self._editor = editor
        self._themes = themes or {}
        self._current_theme = "dracula"
        editor.blockCountChanged.connect(self._update_width)
        editor.updateRequest.connect(self._update_area)
        self._update_width()

    def set_theme(self, theme_name):
        self._current_theme = theme_name
        self.update()

    def _update_width(self):
        digits = len(str(max(1, self._editor.blockCount()))) + 1
        fm = self._editor.fontMetrics()
        space = 3 + fm.horizontalAdvance('9') * digits
        self.setFixedWidth(space)

    def _update_area(self, rect, dy):
        if dy:
            self.scroll(0, dy)
        else:
            self.update()

    def paintEvent(self, event):
        theme = self._themes.get(self._current_theme, {})
        painter = QPainter(self)
        painter.fillRect(event.rect(), QColor(theme.get("line_number_bg", "#252526")))
        painter.setPen(QColor(theme.get("line_number_fg", "#858585")))

        block = self._editor.firstVisibleBlock()
        line_num = block.blockNumber() + 1
        cursor = self._editor.textCursor()
        block_height = self._editor.fontMetrics().height()

        while block.isValid() and block.isVisible():
            block_top = int(self._editor.document().documentLayout().blockBoundingRect(block).top())
            if block_top > event.rect().bottom():
                break

            is_current_line = cursor.blockNumber() == block.blockNumber()

            if is_current_line:
                painter.fillRect(QRect(0, block_top, self.width(), block_height),
                                QColor("#3498db"))
                painter.setPen(QColor(theme.get("line_number_bg", "#252526")))
            else:
                painter.setPen(QColor(theme.get("line_number_fg", "#858585")))

            text = str(line_num)
            painter.drawText(2, block_top, self.width() - 4, block_height,
                           Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
                           text)

            line_num += 1
            block = block.next()
