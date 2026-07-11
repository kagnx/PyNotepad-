#!/usr/bin/env python3
"""
PyNotepad++ Hakkında Penceresi
"""

from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QLabel, QPushButton,
                            QTextBrowser, QHBoxLayout, QTabWidget, QWidget)
from PyQt6.QtCore import Qt, QUrl
from PyQt6.QtGui import QFont, QDesktopServices


class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Hakkında PyNotepad++")
        self.setMinimumSize(500, 400)
        self.setModal(True)

        layout = QVBoxLayout(self)

        # Başlık
        title = QLabel("🔥 PyNotepad++")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; padding: 10px;")
        layout.addWidget(title)

        # Versiyon
        version = QLabel("Versiyon 2.0.0")
        version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        version.setStyleSheet("font-size: 14px; color: gray; padding: 5px;")
        layout.addWidget(version)

        # Sekmeli içerik
        tabs = QTabWidget()

        # Genel Bakış sekmesi
        overview_tab = QWidget()
        overview_layout = QVBoxLayout(overview_tab)
        overview_text = QTextBrowser()
        overview_text.setOpenExternalLinks(True)
        overview_text.setHtml("""
        <h3>PyNotepad++ Nedir?</h3>
        <p>PyNotepad++, PyQt6 tabanlı, çoklu sekme desteği sunan, gelişmiş bir metin/kod editörüdür.</p>

        <h3>Özellikler</h3>
        <ul>
            <li>35+ programlama dili için sözdizimi vurgulama</li>
            <li>Kod biçimlendirme (34 dil desteği)</li>
            <li>12 farklı tema</li>
            <li>Çoklu sekme desteği</li>
            <li>Dosya gezgini</li>
            <li>Bul/değiştir (regex desteği)</li>
            <li>Regex test aracı</li>
            <li>Pomodoro zamanlayıcı</li>
            <li>Kod haritası (minimap)</li>
            <li>Parantez eşleştirme</li>
            <li>Aktif satır vurgulama</li>
            <li>Sürükle-bırak dosya açma</li>
            <li>Otomatik kaydetme</li>
            <li>Plugin desteği</li>
        </ul>
        """)
        overview_layout.addWidget(overview_text)
        tabs.addTab(overview_tab, "Genel Bakış")

        # Kısayollar sekmesi
        shortcuts_tab = QWidget()
        shortcuts_layout = QVBoxLayout(shortcuts_tab)
        shortcuts_text = QTextBrowser()
        shortcuts_text.setHtml("""
        <h3>Klavye Kısayolları</h3>
        <table border="1" cellpadding="5" cellspacing="0">
            <tr><th>İşlem</th><th>Kısayol</th></tr>
            <tr><td>Yeni Dosya</td><td>Ctrl+N</td></tr>
            <tr><td>Dosya Aç</td><td>Ctrl+O</td></tr>
            <tr><td>Kaydet</td><td>Ctrl+S</td></tr>
            <tr><td>Farklı Kaydet</td><td>Ctrl+Shift+S</td></tr>
            <tr><td>Bul/Değiştir</td><td>Ctrl+F</td></tr>
            <tr><td>Kod Biçimlendir</td><td>Ctrl+Alt+F</td></tr>
            <tr><td>Tema Değiştir</td><td>Ctrl+Shift+T</td></tr>
            <tr><td>Sekme Kapat</td><td>Ctrl+W</td></tr>
            <tr><td>Sekme Aç</td><td>Ctrl+T</td></tr>
            <tr><td>Sonraki Sekme</td><td>Ctrl+Tab</td></tr>
            <tr><td>Önceki Sekme</td><td>Ctrl+Shift+Tab</td></tr>
        </table>
        """)
        shortcuts_layout.addWidget(shortcuts_text)
        tabs.addTab(shortcuts_tab, "Kısayollar")

        # Diller sekmesi
        languages_tab = QWidget()
        languages_layout = QVBoxLayout(languages_tab)
        languages_text = QTextBrowser()
        languages_text.setHtml("""
        <h3>Desteklenen Diller (35+)</h3>
        <p><strong>Kod Dilleri:</strong></p>
        <ul>
            <li>Python, JavaScript, TypeScript</li>
            <li>C, C++, C#, Objective-C</li>
            <li>Java, Kotlin, Swift</li>
            <li>Go, Rust</li>
            <li>Ruby, PHP, Perl</li>
            <li>Scala, Lua, Julia</li>
            <li>Haskell, Dart, Elixir</li>
            <li>R, MATLAB, Assembly</li>
        </ul>
        <p><strong>Script Dilleri:</strong></p>
        <ul>
            <li>Bash, Zsh, Fish</li>
            <li>PowerShell, Batch</li>
        </ul>
        <p><strong>Veri Formatları:</strong></p>
        <ul>
            <li>JSON, XML, YAML, TOML</li>
            <li>SQL</li>
        </ul>
        <p><strong>Web:</strong></p>
        <ul>
            <li>HTML, CSS, SCSS, LESS</li>
        </ul>
        <p><strong>Diğer:</strong></p>
        <ul>
            <li>Markdown, Dockerfile</li>
            <li>Gitignore, Config dosyaları</li>
        </ul>
        """)
        languages_layout.addWidget(languages_text)
        tabs.addTab(languages_tab, "Diller")

        # Tema sekmesi
        themes_tab = QWidget()
        themes_layout = QVBoxLayout(themes_tab)
        themes_text = QTextBrowser()
        themes_text.setHtml("""
        <h3>Desteklenen Temalar (12)</h3>
        <ul>
            <li><strong>Light</strong> - Açık tema</li>
            <li><strong>Dark</strong> - Koyu tema</li>
            <li><strong>Dracula</strong> - Dracula teması</li>
            <li><strong>Solarized Light</strong> - Solarized açık tema</li>
            <li><strong>Monokai</strong> - Monokai teması</li>
            <li><strong>One Dark</strong> - Atom One Dark</li>
            <li><strong>Nord</strong> - Nord teması</li>
            <li><strong>Tokyo Night</strong> - Tokyo Night teması</li>
            <li><strong>GitHub Dark</strong> - GitHub koyu tema</li>
            <li><strong>Gruvbox Dark</strong> - Gruvbox koyu tema</li>
            <li><strong>Catppuccin Mocha</strong> - Catppuccin Mocha teması</li>
        </ul>
        """)
        themes_layout.addWidget(themes_text)
        tabs.addTab(themes_tab, "Temalar")

        # Pluginler sekmesi
        plugins_tab = QWidget()
        plugins_layout = QVBoxLayout(plugins_tab)
        plugins_text = QTextBrowser()
        plugins_text.setHtml("""
        <h3>Plugin Desteği</h3>
        <p>PyNotepad++, plugin sistemi ile genişletilebilir.</p>

        <h4>Plugin Oluşturma</h4>
        <pre>
plugins/klasoru/
    └── plugin_adi/
        ├── __init__.py
        └── README.md
        </pre>

        <h4>Plugin Örneği</h4>
        <pre>
# __init__.py
__version__ = "1.0.0"
__author__ = "Yazar"
__description__ = "Plugin açıklaması"

def initialize(plugin_manager):
    print("Plugin yüklendi!")

def on_file_open(file_path, editor):
    print(f"Dosya açıldı: {file_path}")
        </pre>

        <h4>Hook'lar</h4>
        <ul>
            <li><code>on_file_open(file_path, editor)</code> - Dosya açıldığında</li>
            <li><code>on_file_save(file_path, editor)</code> - Dosya kaydedildiğinde</li>
            <li><code>on_text_changed(text, editor)</code> - Metin değiştirildiğinde</li>
            <li><code>on_theme_change(theme_name)</code> - Tema değiştirildiğinde</li>
            <li><code>on_language_change(language)</code> - Dil değiştirildiğinde</li>
        </ul>
        """)
        plugins_layout.addWidget(plugins_text)
        tabs.addTab(plugins_tab, "Pluginler")

        layout.addWidget(tabs)

        # Telif Hakkı
        copyright_label = QLabel("Hakkında:")
        copyright_label.setStyleSheet("font-weight: bold; padding: 5px;")
        layout.addWidget(copyright_label)

        copyright_text = QLabel(
            "Oğuz Kaan FIRAT\n"
            "Copyright © 2026\n"
            "Her Hakkı Saklıdır!"
        )
        copyright_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        copyright_text.setStyleSheet("padding: 5px;")
        layout.addWidget(copyright_text)

        # Kapat butonu
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        close_btn = QPushButton("Kapat")
        close_btn.clicked.connect(self.close)
        btn_layout.addWidget(close_btn)
        layout.addLayout(btn_layout)
