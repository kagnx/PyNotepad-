#!/usr/bin/env python3
"""
PyNotepad++ Kod Haritası (Minimap)
"""

from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QColor


class MinimapWidget(QWidget):
    def __init__(self, editor, themes=None, parent=None):
        super().__init__(parent)
        self._editor = editor
        self._themes = themes or {}
        self._current_theme = "dracula"
        self.setFixedWidth(100)
        self._scale = 0.15
        self._visible_area_color = QColor(255, 255, 255, 30)
        self._editor.viewport().installEventFilter(self)

    def set_theme(self, theme_name):
        self._current_theme = theme_name
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        theme = self._themes.get(self._current_theme, {})

        # Arka plan
        painter.fillRect(event.rect(), QColor(theme.get("panel_bg", "#252526")))

        if not self._editor.document().blockCount():
            return

        # Kod satırlarını çiz
        doc = self._editor.document()
        block = doc.firstVisibleBlock()
        block_number = block.blockNumber()
        top = int(self._editor.blockBoundingGeometry(block).translated(self._editor.contentOffset()).top())
        bottom = top + int(self._editor.blockBoundingRect(block).height())

        painter.setPen(QColor(theme.get("line_number_fg", "#858585")))
        font = painter.font()
        font.setPointSize(1)
        painter.setFont(font)

        while block.isValid() and top <= event.rect().bottom():
            if block.isVisible() and bottom >= event.rect().top():
                # Satırı çiz
                text = block.text()
                if text.strip():
                    # Girinti seviyesine göre renk
                    indent = len(text) - len(text.lstrip())
                    x = 5 + indent * 2
                    y = int(top * self._scale)
                    painter.drawText(x, y, min(len(text) * 1, 90), 2,
                                   Qt.AlignmentFlag.AlignLeft, text.strip()[:30])

            block = block.next()
            top = bottom
            bottom = top + int(self._editor.blockBoundingRect(block).height())
            block_number += 1

        # Görünür alanı göster
        viewport = self._editor.viewport()
        visible_top = self._editor.verticalScrollBar().value()
        visible_height = viewport.height()
        total_height = self._editor.document().size().height()

        if total_height > 0:
            ratio = self._scale
            vis_y = int(visible_top * ratio)
            vis_h = int(visible_height * ratio)

            painter.setBrush(self._visible_area_color)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRect(0, vis_y, self.width(), max(vis_h, 5))
