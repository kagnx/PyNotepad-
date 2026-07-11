#!/usr/bin/env python3
"""
🔥 PyNotepad++ — Tam özellikli masaüstü metin/kod editörü
PyQt6 tabanlı, çoklu sekme, sözdizimi vurgulama, regex test, pomodoro...
"""

import sys
import os
import traceback

# Hata günlüğü
def exception_hook(exc_type, exc_value, exc_tb):
    tb = ''.join(traceback.format_exception(exc_type, exc_value, exc_tb))
    log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'crash.log')
    with open(log_path, 'w', encoding='utf-8') as f:
        f.write(f"Hata: {exc_type.__name__}: {exc_value}\n\n")
        f.write(tb)
    sys.__excepthook__(exc_type, exc_value, exc_tb)

sys.excepthook = exception_hook

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QTabWidget, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox, QMenu,
    QFileDialog, QDockWidget, QGroupBox, QCheckBox, QComboBox, QSpinBox,
    QStatusBar, QSplitter, QToolBar, QDialog, QFormLayout, QScrollArea,
    QListWidget, QListWidgetItem, QTreeWidget, QTreeWidgetItem, QHeaderView,
    QSizePolicy, QTextBrowser, QDialogButtonBox, QPlainTextEdit,
    QTreeView, QProgressBar
)
from PyQt6.QtCore import (
    Qt, QTimer, QSize, pyqtSignal, QObject, QThread, QProcess, QPoint, QDir, QRect, QSortFilterProxyModel
)
from PyQt6.QtGui import (
    QActionGroup, QColor, QFont, QIcon, QKeySequence, QTextCursor, QTextCharFormat,
    QSyntaxHighlighter, QPalette, QDesktopServices, QPainter, QAction, QFileSystemModel
)

from themes import THEMES, CURRENT_THEME
from patterns import PATTERNS, EXTENSION_MAP
from code_formatter import CodeFormatter
from tab_manager import TabManager
from find_replace import FindReplaceDialog
from file_explorer import FileExplorerDock
from regex_test import RegexTestWidget
from pomodoro import PomodoroPanel
from plugins import PluginManager
from about import AboutDialog


# ════════════════════════════════════════════════════════════════
# 🏠 ANA PENCERE
# ════════════════════════════════════════════════════════════════

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("🔥 PyNotepad++")
        self.setMinimumSize(1400, 900)
        self.resize(1600, 1000)

        self._auto_save_timer = QTimer()
        self._auto_save_interval = 30_000
        self._tab_manager = TabManager(patterns=PATTERNS, themes=THEMES)

        # Plugin yöneticisi
        self._plugin_manager = PluginManager()
        self._plugin_manager.load_all_plugins()

        self._setup_ui()
        self._apply_theme(CURRENT_THEME)
        self._setup_shortcuts()

        self._auto_save_timer.timeout.connect(self._auto_save)
        self._auto_save_timer.start(self._auto_save_interval)

        # Sürükle-bırak desteği
        self.setAcceptDrops(True)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        for url in event.mimeData().urls():
            file_path = url.toLocalFile()
            if os.path.isfile(file_path):
                self._tab_manager.open_file(file_path)

    def _setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Dosya Gezgini
        self._file_explorer = FileExplorerDock(themes=THEMES)
        main_layout.addWidget(self._file_explorer, 1)

        # Splitter (Pomodoro + TabWidget)
        splitter = QSplitter(Qt.Orientation.Vertical)
        main_layout.addWidget(splitter, 4)

        self._pomodoro_panel = PomodoroPanel(themes=THEMES)
        splitter.addWidget(self._pomodoro_panel)

        splitter.addWidget(self._tab_manager)
        splitter.setSizes([200, 700])

        self._file_explorer.file_double_clicked.connect(self._safe_open_file)

        self._setup_toolbar()
        self._setup_status_bar()
        self._setup_dock_widgets()

    def _setup_toolbar(self):
        toolbar = QToolBar("Ana Araç Çubuğu")
        toolbar.setMovable(False)
        self.addToolBar(toolbar)

        new_action = QAction("📄  Yeni", self)
        new_action.setShortcut("Ctrl+N")
        new_action.triggered.connect(lambda: self._tab_manager.create_new_tab())
        toolbar.addAction(new_action)

        open_action = QAction("📂  Aç", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.open_file_dialog)
        toolbar.addAction(open_action)

        save_action = QAction("💾  Kaydet", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(lambda: self._tab_manager.save_file())
        toolbar.addAction(save_action)

        save_as_action = QAction("💾  Farklı Kaydet", self)
        save_as_action.setShortcut("Ctrl+Shift+S")
        save_as_action.triggered.connect(lambda: self._tab_manager.save_file_as())
        toolbar.addAction(save_as_action)

        toolbar.addSeparator()

        find_action = QAction("🔍  Ara & Değiştir", self)
        find_action.setShortcut("Ctrl+F")
        find_action.triggered.connect(self._show_find_dialog)
        toolbar.addAction(find_action)

        # Dil seçici
        lang_combo = QComboBox()
        lang_combo.addItems(["Otomatik"] + list(PATTERNS.keys()))
        lang_combo.setFixedWidth(140)
        lang_combo.currentTextChanged.connect(self._change_language)
        toolbar.addWidget(QLabel("Dil:"))
        toolbar.addWidget(lang_combo)

        toolbar.addSeparator()

        # Kod biçimlendirme
        self._code_formatter = CodeFormatter()
        format_action = QAction("✨  Biçimlendir", self)
        format_action.setShortcut("Ctrl+Alt+F")
        format_action.triggered.connect(self._format_current_code)
        toolbar.addAction(format_action)

        toolbar.addSeparator()

        # Hakkında
        about_action = QAction("ℹ️  Hakkında", self)
        about_action.triggered.connect(self._show_about_dialog)
        toolbar.addAction(about_action)

    def _setup_status_bar(self):
        self._status_label = QLabel("Hazır")
        self.statusBar().addWidget(self._status_label, stretch=1)

        self._cursor_pos_label = QLabel("Satır: 1, Sütun: 1")
        self._cursor_pos_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.statusBar().addPermanentWidget(self._cursor_pos_label)

        self._encoding_label = QLabel("UTF-8")
        self._encoding_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.statusBar().addPermanentWidget(self._encoding_label)

    def _setup_dock_widgets(self):
        regex_dock = QDockWidget("📊 Regex Test", self)
        regex_widget = RegexTestWidget(themes=THEMES)
        regex_dock.setWidget(regex_widget)
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, regex_dock)

    def _setup_shortcuts(self):
        theme_action = QAction("Tema Değiştir", self)
        theme_action.setShortcut("Ctrl+Shift+T")
        theme_action.triggered.connect(self._cycle_theme)
        self.addAction(theme_action)

        find_all_action = QAction("Tümünde Ara", self)
        find_all_action.setShortcut("Ctrl+Shift+F")
        find_all_action.triggered.connect(self._show_find_dialog)
        self.addAction(find_all_action)

        about_action = QAction("Hakkında", self)
        about_action.setShortcut("F1")
        about_action.triggered.connect(self._show_about_dialog)
        self.addAction(about_action)

        # Sekmeler arası geçiş
        next_tab_action = QAction("Sonraki Sekme", self)
        next_tab_action.setShortcut("Ctrl+Tab")
        next_tab_action.triggered.connect(self._next_tab)
        self.addAction(next_tab_action)

        prev_tab_action = QAction("Önceki Sekme", self)
        prev_tab_action.setShortcut("Ctrl+Shift+Tab")
        prev_tab_action.triggered.connect(self._prev_tab)
        self.addAction(prev_tab_action)

        # Sekme kapatma
        close_tab_action = QAction("Sekmeyi Kapat", self)
        close_tab_action.setShortcut("Ctrl+W")
        close_tab_action.triggered.connect(self._close_current_tab)
        self.addAction(close_tab_action)

        # Yeni sekme
        new_tab_action = QAction("Yeni Sekme", self)
        new_tab_action.setShortcut("Ctrl+T")
        new_tab_action.triggered.connect(self._new_tab)
        self.addAction(new_tab_action)

        # Sekme numaraları ile geçiş (Ctrl+1, Ctrl+2, ...)
        for i in range(1, 10):
            tab_num_action = QAction(f"Sekme {i}", self)
            tab_num_action.setShortcut(f"Ctrl+{i}")
            tab_num_action.triggered.connect(lambda checked, idx=i-1: self._switch_to_tab(idx))
            self.addAction(tab_num_action)

    def _next_tab(self):
        """Sonraki sekmeye geç"""
        current_idx = self._tab_manager._tabs.currentIndex()
        count = self._tab_manager._tabs.count()
        if count > 0:
            next_idx = (current_idx + 1) % count
            self._tab_manager._tabs.setCurrentIndex(next_idx)

    def _prev_tab(self):
        """Önceki sekmeye geç"""
        current_idx = self._tab_manager._tabs.currentIndex()
        count = self._tab_manager._tabs.count()
        if count > 0:
            prev_idx = (current_idx - 1) % count
            self._tab_manager._tabs.setCurrentIndex(prev_idx)

    def _close_current_tab(self):
        """Mevcut sekmeyi kapat"""
        self._tab_manager.close_current_tab()

    def _new_tab(self):
        """Yeni sekme aç"""
        self._tab_manager.create_new_tab()

    def _switch_to_tab(self, index):
        """Belirtilen indekse geç"""
        if 0 <= index < self._tab_manager._tabs.count():
            self._tab_manager._tabs.setCurrentIndex(index)

    def _cycle_theme(self):
        global CURRENT_THEME
        theme_names = list(THEMES.keys())
        current_idx = theme_names.index(CURRENT_THEME) if CURRENT_THEME in theme_names else 0
        next_idx = (current_idx + 1) % len(theme_names)
        new_theme = theme_names[next_idx]

        CURRENT_THEME = new_theme
        self._apply_theme(new_theme)

        # Plugin hook'unu tetikle
        self._plugin_manager.trigger_hook("on_theme_change", new_theme)

    def _apply_theme(self, name):
        t = THEMES.get(name, THEMES["dark"])

        def lighten_color(hex_color, amount=30):
            try:
                color = QColor(hex_color)
                h, s, v, a = color.getHsv()
                v = min(255, v + amount)
                color.setHsv(h, s, v, a)
                return color.name()
            except:
                return hex_color

        accent_hover = lighten_color(t['accent'])

        qss = f"""
            QMainWindow {{ background-color: {t['bg']}; }}
            QMenuBar {{
                background-color: {t['panel_bg']}; color: {t['fg']};
                border-bottom: 1px solid {t['border']};
            }}
            QMenu {{
                background-color: {t['bg']}; color: {t['fg']};
                border: 1px solid {t['border']};
            }}
            QMenu::item:selected {{
                background-color: {t['accent']}; color: white;
            }}
            QLabel {{ color: {t['fg']}; }}
            QPushButton {{
                background-color: {t['accent']}; color: white; padding: 5px 12px;
                border-radius: 3px; min-width: 80px;
            }}
            QPushButton:hover {{ background-color: {accent_hover}; }}
            QTabBar::tab {{
                background-color: {t['tab_inactive']}; color: {t['fg']};
                padding: 6px 14px; margin-right: 2px; border-top-left-radius: 3px; border-top-right-radius: 3px;
            }}
            QTabBar::tab:selected {{
                background-color: {t['tab_active']}; color: {t['fg']}; font-weight: bold;
            }}
            QDockWidget::title {{
                background-color: {t['panel_bg']}; padding: 5px; border-bottom: 1px solid {t['border']};
                font-weight: bold;
            }}
            QStatusBar {{
                background-color: {t['statusbar_bg']}; color: {t['statusbar_fg']}; font-size: 12px;
            }}
            QToolTip {{
                background-color: {t['panel_bg']}; border: 1px solid {t['border']}; padding: 4px;
            }}
            QListWidget, QTextEdit, QLineEdit, QComboBox {{
                background-color: {t['editor_bg']}; color: {t['fg']};
                border: 1px solid {t['border']}; padding: 4px;
            }}
            QPlainTextEdit {{
                background-color: {t['editor_bg']}; color: {t['fg']};
                border: 1px solid {t['border']};
            }}
        """

        self.setStyleSheet(qss)

        # Editör temasını güncelle
        for editor in self._tab_manager.get_all_editors():
            editor.set_theme(name)

    def _change_language(self, lang):
        if lang == "Otomatik":
            path = self._tab_manager.current_path
            if path:
                from pathlib import Path
                ext = Path(path).suffix.lower()
                detected = EXTENSION_MAP.get(ext, "python")
                if detected:
                    lang = detected
                else:
                    lang = "python"
            else:
                lang = "python"

        editor = self._tab_manager._get_editor_from_tab(self._tab_manager._tabs.currentIndex())
        if editor:
            editor.set_language(lang.lower().replace(" ", "_"))

            # Plugin hook'unu tetikle
            self._plugin_manager.trigger_hook("on_language_change", lang)

    def _safe_open_file(self, path):
        """Güvenli dosya açma - hata yakalama ile"""
        try:
            self._tab_manager.open_file(path)
        except Exception as e:
            QMessageBox.critical(
                self, "Hata",
                f"Dosya açılamadı:\n{path}\n\nHata: {e}"
            )

    def open_file_dialog(self):
        filters = (
            "Tüm Dosyalar (*.*);;"
            "Metin Dosyaları (*.py *.js *.ts *.html *.css *.c *.cpp *.h *.hpp *.java *.go *.rs *.rb *.php "
            "*.sql *.kt *.swift *.scala *.lua *.pl *.r *.jl *.hs *.dart *.ex *.asm *.sh *.ps1 *.json *.xml "
            "*.yaml *.yml *.toml *.md *.txt *.csv *.cfg *.ini *.conf *.dockerfile);;"
            "Python (*.py);;"
            "JavaScript (*.js);;"
            "TypeScript (*.ts);;"
            "HTML (*.html);;"
            "CSS (*.css);;"
            "C (*.c *.h);;"
            "C++ (*.cpp *.hpp);;"
            "Java (*.java);;"
            "Go (*.go);;"
            "Rust (*.rs);;"
            "Ruby (*.rb);;"
            "PHP (*.php);;"
            "SQL (*.sql);;"
            "Kotlin (*.kt);;"
            "Swift (*.swift);;"
            "Scala (*.scala);;"
            "Lua (*.lua);;"
            "Perl (*.pl);;"
            "R (*.r);;"
            "Julia (*.jl);;"
            "Haskell (*.hs);;"
            "Dart (*.dart);;"
            "Elixir (*.ex);;"
            "Assembly (*.asm);;"
            "Shell (*.sh);;"
            "PowerShell (*.ps1);;"
            "JSON (*.json);;"
            "XML (*.xml);;"
            "YAML (*.yaml *.yml);;"
            "TOML (*.toml);;"
            "Markdown (*.md);;"
            "Metin (*.txt *.csv);;"
            "Yapılandırma (*.cfg *.ini *.conf);;"
            "Docker (*.dockerfile)"
        )
        path, _ = QFileDialog.getOpenFileName(self, "Dosya Aç", "", filters)

        if path:
            self._tab_manager.open_file(path)

    def _show_find_dialog(self):
        dialog = FindReplaceDialog(self)
        editor = self._tab_manager._get_editor_from_tab(self._tab_manager._tabs.currentIndex())
        if editor:
            dialog.set_editor(editor._editor)
        else:
            return
        dialog.exec()

    def _show_about_dialog(self):
        dialog = AboutDialog(self)
        dialog.exec()

    def _format_current_code(self):
        idx = self._tab_manager._tabs.currentIndex()
        if idx < 0 or idx >= len(self._tab_manager._tab_data):
            return

        editor = self._tab_manager._get_editor_from_tab(idx)
        if not editor:
            return

        lang = editor.language
        code = editor.get_text()

        formatted = self._code_formatter.format_code(code, lang)
        editor.set_text(formatted)

        self._status_label.setText(f"✅ Kod {lang} diline göre biçimlendirildi")

    def _auto_save(self):
        idx = self._tab_manager._tabs.currentIndex()
        if idx < 0 or idx >= len(self._tab_manager._tab_data):
            return

        data = self._tab_manager._tab_data[idx]
        if not data.get("path"):
            return

        editor = self._tab_manager._get_editor_from_tab(idx)
        if not editor:
            return

        try:
            with open(data["path"], 'w', encoding='utf-8') as f:
                f.write(editor.get_text())

            self._status_label.setText(f"💾 Otomatik kaydedildi: {os.path.basename(data['path'])}")

            # Plugin hook'unu tetikle
            self._plugin_manager.trigger_hook("on_file_save", data["path"], editor)

        except Exception as e:
            self._status_label.setText(f"⚠️ Otomatik kaydetme hatası: {e}")

    def closeEvent(self, event):
        unsaved = []
        for idx, data in enumerate(self._tab_manager._tab_data):
            if data.get("dirty", False):
                unsaved.append(data.get("path", f"Sekme {idx+1}"))

        if unsaved:
            reply = QMessageBox.question(
                self, "Çıkış Uyarısı",
                f"{len(unsaved)} dosya kaydedilmedi.\n\nTüm değişiklikler kaybedilecek. Devam etmek istiyor musunuz?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            )
            if reply == QMessageBox.StandardButton.No:
                event.ignore()
                return

        self._auto_save_timer.stop()
        super().closeEvent(event)


# ════════════════════════════════════════════════════════════════
# 🚀 UYGULAMA BAŞLATMA
# ════════════════════════════════════════════════════════════════

def main():
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
