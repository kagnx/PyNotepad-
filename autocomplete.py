#!/usr/bin/env python3
"""
PyNotepad++ Otomatik Tamamlama
"""

import re
from PyQt6.QtWidgets import QPlainTextEdit, QApplication, QAbstractItemView
from PyQt6.QtCore import QObject, QTimer, Qt, QEvent
from PyQt6.QtGui import QFont, QKeySequence, QTextCursor


# patterns.py'deki regex desenlerinden kelime listesi çıkaran fonksiyon
def extract_keywords_from_patterns(patterns, lang):
    """Belirli bir dilin desenlerinden keyword/builtin/type kelimelerini çıkarır."""
    words = set()
    lang_patterns = patterns.get(lang, [])

    for rule in lang_patterns:
        name = rule.get("name", "")
        if name in ("keyword", "builtin", "type"):
            pattern_str = rule.get("pattern", "")
            # \b(...)\b formatındaki gruplardan kelimeleri çıkar
            match = re.search(r"\(([^)]+)\)", pattern_str)
            if match:
                alternatives = match.group(1)
                for word in alternatives.split("|"):
                    word = word.strip()
                    if word and not word.startswith("\\") and not word.startswith("(?"):
                        words.add(word)
    return sorted(words)


class CodeCompleter(QObject):
    """Çoklu dil destekli otomatik tamamlama motoru."""

    def __init__(self, editor: QPlainTextEdit, patterns: dict, parent=None):
        super().__init__(parent)
        self._editor = editor
        self._patterns = patterns
        self._current_lang = "python"
        self._word_list = []
        self._popup_visible = False
        self._selected_index = -1

        # Otomatik tetikleme zamanlayıcısı
        self._auto_timer = QTimer(self)
        self._auto_timer.setSingleShot(True)
        self._auto_timer.setInterval(400)
        self._auto_timer.timeout.connect(self._auto_trigger)

        # Event filter'ı editöre kur
        self._editor.installEventFilter(self)

        # İlk kelime listesini yükle
        self._update_word_list(self._current_lang)

    def _update_word_list(self, lang):
        self._current_lang = lang
        self._word_list = extract_keywords_from_patterns(self._patterns, lang)

    def set_language(self, lang):
        self._update_word_list(lang)

    def set_theme(self, theme):
        pass

    def eventFilter(self, obj, event):
        if obj != self._editor:
            return False

        if event.type() == QEvent.Type.KeyPress:
            return self._handle_key_press(event)
        return False

    def _handle_key_press(self, event):
        key = event.key()
        modifiers = event.modifiers()

        # Ctrl+Space → manuel tetikleme
        if key == Qt.Key.Key_Space and modifiers == Qt.KeyboardModifier.ControlModifier:
            self._show_completions()
            return True

        # Popup açıkken tuş yönetimi
        if self._popup_visible:
            if key == Qt.Key.Key_Escape:
                self._hide_completions()
                return True
            elif key == Qt.Key.Key_Return or key == Qt.Key.Key_Enter:
                self._accept_completion()
                return True
            elif key == Qt.Key.Key_Tab:
                self._accept_completion()
                return True
            elif key == Qt.Key.Key_Up:
                self._navigate(-1)
                return True
            elif key == Qt.Key.Key_Down:
                self._navigate(1)
                return True

        # Otomatik tetikleme: harf/rakam yazıldığında zamanlayıcıyı başlat
        if event.text().isalnum() or event.text() == "_":
            self._auto_timer.start()
        else:
            self._auto_timer.stop()
            if self._popup_visible:
                self._hide_completions()

        return False

    def _get_prefix(self):
        """İmlecin solundaki kelime önekini döndür."""
        cursor = self._editor.textCursor()
        cursor.movePosition(
            QTextCursor.MoveOperation.Left,
            QTextCursor.MoveMode.MoveAnchor,
        )
        cursor.select(QTextCursor.SelectionMode.WordUnderCursor)
        return cursor.selectedText()

    def _get_word_at_cursor(self):
        cursor = self._editor.textCursor()
        cursor.select(QTextCursor.SelectionMode.WordUnderCursor)
        return cursor.selectedText()

    def _filter_words(self, prefix):
        if not prefix:
            return self._word_list[:15]
        prefix_lower = prefix.lower()
        return [w for w in self._word_list if w.lower().startswith(prefix_lower)][:15]

    def _auto_trigger(self):
        """Otomatik tetikleme: en az 2 karakter yazıldığında popup'ı göster."""
        prefix = self._get_prefix()
        if len(prefix) >= 2:
            matches = self._filter_words(prefix)
            if matches:
                self._show_completions_with(matches, prefix)
            else:
                self._hide_completions()
        else:
            self._hide_completions()

    def _show_completions(self):
        prefix = self._get_prefix()
        matches = self._filter_words(prefix)
        if matches:
            self._show_completions_with(matches, prefix)
        else:
            self._hide_completions()

    def _show_completions_with(self, matches, prefix):
        """Popup'ı göster ve seçenekleri listele."""
        self._popup_visible = True
        self._matches = matches
        self._prefix = prefix
        self._selected_index = 0

        # Popup penceresi oluştur
        self._create_popup(matches)

    def _create_popup(self, matches):
        """Seçenekleri gösteren popup oluştur."""
        from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget, QListWidgetItem
        from PyQt6.QtCore import QPoint
        from PyQt6.QtGui import QColor

        # Mevcut popup varsa kapat
        if hasattr(self, '_popup') and self._popup is not None:
            self._popup.close()

        # Popup penceresi
        self._popup = QWidget(None, Qt.WindowType.Popup)
        self._popup.setFixedSize(280, min(250, 30 * len(matches) + 10))

        layout = QVBoxLayout(self._popup)
        layout.setContentsMargins(2, 2, 2, 2)

        # Seçenek listesi
        self._list = QListWidget()
        self._list.setFont(QFont("Consolas", 11))
        self._list.setSpacing(1)

        for i, word in enumerate(matches):
            item = QListWidgetItem(word)
            item.setData(Qt.ItemDataRole.UserRole, word)
            self._list.addItem(item)

        self._list.setCurrentRow(0)
        layout.addWidget(self._list)

        # Tema rengi uygula
        self._apply_theme()

        # İmlecin altına konumlandır
        self._position_popup()

        self._popup.show()
        self._list.setFocus()

        # Listeden tıklama ile seçim
        self._list.itemDoubleClicked.connect(self._on_item_double_clicked)

    def _apply_theme(self):
        """Popup'a tema rengi uygula."""
        try:
            from themes import THEMES, CURRENT_THEME
            theme = THEMES.get(CURRENT_THEME, THEMES.get("dracula", {}))

            bg = theme.get("panel_bg", "#2b2b2b")
            fg = theme.get("fg", "#f8f8f2")
            border = theme.get("border", "#44475a")
            accent = theme.get("accent", "#bd93f9")
            editor_bg = theme.get("editor_bg", "#282a36")

            self._popup.setStyleSheet(f"""
                QWidget {{
                    background-color: {bg};
                    border: 1px solid {border};
                }}
                QListWidget {{
                    background-color: {editor_bg};
                    color: {fg};
                    border: none;
                    outline: none;
                    padding: 2px;
                }}
                QListWidget::item {{
                    padding: 4px 8px;
                    border-radius: 3px;
                }}
                QListWidget::item:selected {{
                    background-color: {accent};
                    color: #ffffff;
                }}
                QListWidget::item:hover {{
                    background-color: {border};
                }}
            """)
        except Exception:
            pass

    def _position_popup(self):
        """Popup'ı imlecin hemen altına konumlandır."""
        from PyQt6.QtGui import QTextCursor
        cursor = self._editor.textCursor()
        # İmlecin ekran koordinatlarını al
        rect = self._editor.cursorRect(cursor)
        global_pos = self._editor.mapToGlobal(rect.bottomLeft())
        self._popup.move(global_pos.x(), global_pos.y() + 2)

    def _navigate(self, direction):
        """Popup listesinde yukarı/aşağı gezin."""
        if not hasattr(self, '_list'):
            return
        row = self._list.currentRow() + direction
        row = max(0, min(row, self._list.count() - 1))
        self._list.setCurrentRow(row)

    def _accept_completion(self):
        """Seçili tamamlamayı kabul et ve editöre ekle."""
        if not hasattr(self, '_list') or not self._popup_visible:
            return

        item = self._list.currentItem()
        if item:
            word = item.data(Qt.ItemDataRole.UserRole)
            self._insert_completion(word)

        self._hide_completions()

    def _insert_completion(self, word):
        """Tamamlanan kelimeyi editöre ekle."""
        cursor = self._editor.textCursor()

        # Mevcut prefix'i sil
        cursor.movePosition(
            QTextCursor.MoveOperation.Left,
            QTextCursor.MoveMode.MoveAnchor,
            len(self._prefix),
        )
        cursor.removeSelectedText()

        # Yeni kelimeyi ekle
        cursor.insertText(word)
        self._editor.setTextCursor(cursor)

    def _on_item_double_clicked(self, item):
        """Listeden çift tıklama ile seçim."""
        word = item.data(Qt.ItemDataRole.UserRole)
        self._insert_completion(word)
        self._hide_completions()

    def _hide_completions(self):
        """Popup'ı gizle."""
        self._popup_visible = False
        if hasattr(self, '_popup') and self._popup is not None:
            self._popup.close()
            self._popup = None

    @property
    def is_visible(self):
        return self._popup_visible
