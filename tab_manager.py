#!/usr/bin/env python3
"""
PyNotepad++ Sekme Yönetimi
"""

import os
from pathlib import Path
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QTabWidget, QMessageBox,
                            QFileDialog, QMenu)
from PyQt6.QtGui import QAction
from PyQt6.QtCore import Qt, pyqtSignal

from code_editor import CodeEditor
from patterns import EXTENSION_MAP


class TabManager(QWidget):
    tab_closed = pyqtSignal(int, str)
    tab_changed = pyqtSignal(int)
    new_tab_requested = pyqtSignal()

    def __init__(self, patterns=None, themes=None, parent=None):
        super().__init__(parent)

        self._patterns = patterns or {}
        self._themes = themes or {}
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)

        self._tabs = QTabWidget()
        self._tabs.setTabsClosable(True)
        self._tabs.setMovable(True)
        self._tabs.setDocumentMode(True)
        self._tabs.tabCloseRequested.connect(self._close_tab)
        self._tabs.currentChanged.connect(self._on_tab_changed)

        self._tabs.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self._tabs.customContextMenuRequested.connect(self._context_menu)

        self._layout.addWidget(self._tabs, stretch=1)

        self._tab_data = []   # her eleman: {"path": str|None, "dirty": bool, "lang": str}

    @property
    def current_path(self):
        idx = self._tabs.currentIndex()
        if 0 <= idx < len(self._tab_data):
            return self._tab_data[idx].get("path", None)
        return None

    @property
    def current_dirty(self):
        idx = self._tabs.currentIndex()
        if 0 <= idx < len(self._tab_data):
            return self._tab_data[idx].get("dirty", False)
        return False

    @current_dirty.setter
    def current_dirty(self, value):
        idx = self._tabs.currentIndex()
        if 0 <= idx < len(self._tab_data):
            self._tab_data[idx]["dirty"] = value
            self._update_tab_title(idx)

    def create_new_tab(self, lang="python", text=""):
        tab_widget = QWidget()
        editor_layout = QVBoxLayout(tab_widget)
        editor_layout.setContentsMargins(0, 0, 0, 0)

        code_editor = CodeEditor(lang=lang, patterns=self._patterns, themes=self._themes)
        code_editor.text_modified.connect(self._mark_dirty)
        editor_layout.addWidget(code_editor)

        idx = self._tabs.addTab(tab_widget, f"Yeni {len(self._tab_data)+1}")
        self._tab_data.append({"path": None, "dirty": False, "lang": lang})

        code_editor.set_text(text)
        self._tabs.setCurrentIndex(idx)
        return code_editor

    def _read_file_with_encoding(self, path):
        """Dosyayı farklı encoding'lerle okumayı dene"""
        encodings = ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252', 'iso-8859-9', 'ascii']

        for encoding in encodings:
            try:
                with open(path, 'r', encoding=encoding) as f:
                    text = f.read()
                return text, encoding
            except (UnicodeDecodeError, UnicodeError):
                continue
            except Exception as e:
                continue

        # Hiçbir encoding çalışmazsa, latin-1 ile hata yutarak dene
        try:
            with open(path, 'r', encoding='latin-1', errors='replace') as f:
                text = f.read()
            return text, "latin-1 (replace)"
        except Exception as e:
            return None, str(e)

    def open_file(self, path):
        try:
            # Dosya var mı kontrolü
            if not os.path.exists(path):
                QMessageBox.warning(None, "Hata", f"Dosya bulunamadı:\n{path}")
                return None

            # Dosyayı oku
            text, encoding_info = self._read_file_with_encoding(path)
            if text is None:
                QMessageBox.critical(None, "Hata", f"Dosya açılamadı:\n{encoding_info}")
                return None

            # Zaten açık mı?
            for idx, data in enumerate(self._tab_data):
                if data["path"] == path:
                    try:
                        editor = self._get_editor_from_tab(idx)
                        if editor:
                            editor.set_text(text)
                            data["dirty"] = False
                            self._update_tab_title(idx)
                    except Exception as e:
                        QMessageBox.critical(None, "Hata", f"Dosya yeniden yüklenemedi:\n{e}")
                    self._tabs.setCurrentIndex(idx)
                    return self._get_editor_from_tab(idx)

            # Yeni sekme oluştur
            ext = Path(path).suffix.lower()
            lang = EXTENSION_MAP.get(ext, None) or "python"

            tab_widget = QWidget()
            editor_layout = QVBoxLayout(tab_widget)
            editor_layout.setContentsMargins(0, 0, 0, 0)

            code_editor = CodeEditor(lang=lang, patterns=self._patterns, themes=self._themes)
            code_editor.text_modified.connect(self._mark_dirty)
            editor_layout.addWidget(code_editor)

            idx = self._tabs.addTab(tab_widget, os.path.basename(path))
            self._tab_data.append({"path": path, "dirty": False, "lang": lang})

            code_editor.set_text(text)
            self._tabs.setCurrentIndex(idx)
            return code_editor

        except Exception as e:
            QMessageBox.critical(None, "Hata", f"Beklenmeyen hata:\n{e}")
            return None

    def save_file(self):
        idx = self._tabs.currentIndex()
        if idx < 0 or idx >= len(self._tab_data):
            return False

        data = self._tab_data[idx]
        if not data["path"]:
            return self.save_file_as()

        try:
            editor = self._get_editor_from_tab(idx)
            if not editor:
                return False

            with open(data["path"], 'w', encoding='utf-8') as f:
                f.write(editor.get_text())

            data["dirty"] = False
            self._update_tab_title(idx)
            return True
        except Exception as e:
            QMessageBox.critical(None, "Hata", f"Dosya kaydedilemedi:\n{e}")
            return False

    def save_file_as(self):
        filters = "Tüm Dosyalar (*.*);;Python (*.py);;JavaScript (*.js);;TypeScript (*.ts);;HTML (*.html);;CSS (*.css);;C (*.c);;C++ (*.cpp);;Java (*.java);;Go (*.go);;Rust (*.rs);;Ruby (*.rb);;PHP (*.php);;SQL (*.sql);;Kotlin (*.kt);;Swift (*.swift);;Scala (*.scala);;Lua (*.lua);;Perl (*.pl);;R (*.r);;Julia (*.jl);;Haskell (*.hs);;Dart (*.dart);;Elixir (*.ex);;Assembly (*.asm);;Shell (*.sh);;PowerShell (*.ps1);;JSON (*.json);;XML (*.xml);;YAML (*.yaml);;TOML (*.toml);;Markdown (*.md);;Metin (*.txt)"
        path, _ = QFileDialog.getSaveFileName(self, "Farklı Kaydet", "", filters)

        if not path:
            return False

        idx = self._tabs.currentIndex()
        if idx < 0 or idx >= len(self._tab_data):
            return False

        data = self._tab_data[idx]
        data["path"] = path
        ext_lang = EXTENSION_MAP.get(Path(path).suffix.lower(), None)
        data["lang"] = ext_lang or data.get("lang", "python")

        editor = self._get_editor_from_tab(idx)
        if editor:
            editor.set_language(data["lang"])

        return self.save_file()

    def close_current_tab(self):
        idx = self._tabs.currentIndex()
        if idx < 0 or idx >= len(self._tab_data):
            return

        data = self._tab_data[idx]
        if data.get("dirty", False):
            reply = QMessageBox.question(
                self, "Kaydet?",
                f"'{data.get('path', 'Bilinmeyen Dosya')}' kaydedilmedi.\n"
                "Değişiklikler kaydedilsin mi?",
                QMessageBox.StandardButton.Save | QMessageBox.StandardButton.Discard | QMessageBox.StandardButton.Cancel,
            )
            if reply == QMessageBox.StandardButton.Save:
                if not self.save_file():
                    return
            elif reply == QMessageBox.StandardButton.Cancel:
                return

        self._close_tab(idx)

    def _close_tab(self, idx):
        if idx < 0 or idx >= len(self._tab_data):
            return

        path = self._tab_data[idx].get("path", "")
        self._tab_data.pop(idx)
        self._tabs.removeTab(idx)
        self.tab_closed.emit(idx, path)

    def _mark_dirty(self):
        idx = self._tabs.currentIndex()
        if 0 <= idx < len(self._tab_data):
            self._tab_data[idx]["dirty"] = True
            self._update_tab_title(idx)

    def _update_tab_title(self, idx):
        if idx < 0 or idx >= len(self._tab_data):
            return

        data = self._tab_data[idx]
        path = data.get("path")
        filename = os.path.basename(path) if path else f"Yeni {idx+1}"
        dirty_marker = "● " if data.get("dirty", False) else ""
        self._tabs.setTabText(idx, dirty_marker + filename)

    def _on_tab_changed(self, idx):
        self.tab_changed.emit(idx)

    def _context_menu(self, pos):
        menu = QMenu()
        current_idx = self._tabs.currentIndex()

        close_action = QAction("Kapat", menu)
        close_action.triggered.connect(lambda: self._close_tab(current_idx))
        menu.addAction(close_action)

        close_others = QAction("Diğerlerini Kapat", menu)
        close_others.triggered.connect(self._close_others)
        menu.addAction(close_others)

        close_all = QAction("Tümünü Kapat", menu)
        close_all.triggered.connect(self._close_all)
        menu.addAction(close_all)

        menu.exec(self._tabs.mapToGlobal(pos))

    def _close_others(self):
        current = self._tabs.currentIndex()
        for i in range(self._tabs.count() - 1, -1, -1):
            if i != current:
                self._close_tab(i)

    def _close_all(self):
        for i in range(self._tabs.count() - 1, -1, -1):
            self._close_tab(i)

    def _get_editor_from_tab(self, idx):
        tab_widget = self._tabs.widget(idx)
        if tab_widget:
            for child in tab_widget.findChildren(QWidget):
                if isinstance(child, CodeEditor):
                    return child
        return None

    def get_all_editors(self):
        editors = []
        for i in range(self._tabs.count()):
            editor = self._get_editor_from_tab(i)
            if editor:
                editors.append(editor)
        return editors
