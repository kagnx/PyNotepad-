#!/usr/bin/env python3
"""
PyNotepad++ Dosya Gezgini
"""

import os
from pathlib import Path
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QLineEdit,
                            QTreeView)
from PyQt6.QtGui import QFileSystemModel
from PyQt6.QtCore import Qt, QDir, pyqtSignal, QSortFilterProxyModel


class FileExplorerDock(QWidget):
    file_double_clicked = pyqtSignal(str)

    def __init__(self, themes=None, parent=None):
        super().__init__(parent)

        self._themes = themes or {}
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(5, 5, 5, 5)

        header = QLabel("📁 Dosya Gezgini")
        header.setStyleSheet(f"font-weight: bold; font-size: 14px; padding: 5px;")
        self._layout.addWidget(header)

        self._search_edit = QLineEdit()
        self._search_edit.setPlaceholderText("Dosyada ara...")
        self._layout.addWidget(self._search_edit)

        self._model = QFileSystemModel()
        self._model.setFilter(QDir.Filter.NoDotAndDotDot | QDir.Filter.Files)
        self._model.setNameFilters([
            "*.py", "*.pyw", "*.pyi",
            "*.js", "*.jsx", "*.mjs", "*.cjs",
            "*.ts", "*.tsx", "*.mts", "*.cts",
            "*.html", "*.htm", "*.xhtml",
            "*.css", "*.scss", "*.less",
            "*.c", "*.h", "*.cpp", "*.hpp", "*.cxx", "*.hxx", "*.cc", "*.hh",
            "*.cs",
            "*.java",
            "*.kt", "*.kts",
            "*.swift",
            "*.go",
            "*.rs",
            "*.rb", "*.erb", "*.rake",
            "*.php",
            "*.sql",
            "*.scala",
            "*.lua",
            "*.pl", "*.pm",
            "*.r", "*.R",
            "*.jl",
            "*.hs", "*.lhs",
            "*.dart",
            "*.ex", "*.exs",
            "*.m", "*.mm",
            "*.asm", "*.s", "*.S",
            "*.sh", "*.bash", "*.zsh", "*.fish",
            "*.ps1", "*.psm1", "*.psd1",
            "*.json", "*.jsonl",
            "*.xml",
            "*.yaml", "*.yml",
            "*.toml",
            "*.md", "*.markdown",
            "*.txt", "*.csv",
            "*.cfg", "*.ini", "*.conf",
            "*.dockerfile", "*.Dockerfile",
        ])

        class FileOnlyProxy(QSortFilterProxyModel):
            def filterAcceptsRow(self, source_row, source_parent):
                index = self.sourceModel().index(source_row, 0, source_parent)
                if not index.isValid():
                    return False
                if self.sourceModel().isDir(index):
                    return False
                ext = self.sourceModel().suffix(index).lower()
                return bool(ext)

        self._proxy = FileOnlyProxy(self)
        self._proxy.setSourceModel(self._model)

        self._tree = QTreeView()
        self._tree.setHeaderHidden(True)
        self._tree.setModel(self._proxy)
        self._tree.setAnimated(False)

        for i in range(1, self._model.columnCount()):
            self._tree.setColumnHidden(i, True)

        self._layout.addWidget(self._tree, 1)

        self._proxy.modelReset.connect(lambda: self._tree.expandToDepth(1))
        self._tree.doubleClicked.connect(self._on_double_click)

    def load_path(self, path):
        if not os.path.isdir(path):
            return
        self._model.setRootPath(path)
        idx = self._model.index(path)
        self._tree.setRootIndex(self._proxy.mapFromSource(idx))
        self._tree.setColumnHidden(0, False)

    def _on_double_click(self, proxy_index):
        source_index = self._proxy.mapToSource(proxy_index)
        if not source_index.isValid():
            return

        file_path = self._model.filePath(source_index)
        self.file_double_clicked.emit(file_path)
