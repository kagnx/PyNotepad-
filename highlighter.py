#!/usr/bin/env python3
"""
PyNotepad++ Sözdizimi Vurgulayıcı
"""

import re
from PyQt6.QtGui import QSyntaxHighlighter, QTextCharFormat, QFont, QColor


class SyntaxHighlighter(QSyntaxHighlighter):
    def __init__(self, document, lang="python", patterns=None, parent=None):
        super().__init__(document)
        self._lang = lang
        self._patterns = patterns or {}
        self._formats = {}
        self._rules = []
        self._error_count = 0
        self._recompile()

    def _recompile(self):
        self._formats.clear()
        self._rules.clear()
        self._error_count = 0

        try:
            rules = self._patterns.get(self._lang, [])
            if not rules:
                return

            for rule in rules:
                try:
                    name = rule.get("name", "")
                    color = rule.get("color")
                    flags_str = rule.get("flags", "")
                    font_style = rule.get("font_style")
                    underline = rule.get("underline", False)

                    fmt = QTextCharFormat()
                    if color:
                        try:
                            fmt.setForeground(QColor(color.red(), color.green(), color.blue()))
                        except:
                            pass
                    if font_style == "Bold":
                        fmt.setFontWeight(QFont.Weight.Bold)
                    elif font_style == "Italic":
                        fmt.setFontItalic(True)
                    if underline:
                        fmt.setFontUnderline(True)

                    self._formats[name] = fmt

                    regex_str = rule.get("pattern", "")
                    if not regex_str:
                        continue

                    flags = 0
                    for f in flags_str.split("|"):
                        f = f.strip()
                        if f == "MULTILINE":
                            flags |= re.MULTILINE
                        elif f == "DOTALL":
                            flags |= re.DOTALL

                    try:
                        compiled = re.compile(regex_str, flags)
                        self._rules.append((compiled, fmt))
                    except re.error:
                        self._error_count += 1
                        continue
                except Exception:
                    self._error_count += 1
                    continue
        except Exception:
            pass

    def set_language(self, lang):
        self._lang = lang
        self._recompile()
        try:
            self.rehighlight()
        except Exception:
            pass

    def highlightBlock(self, text):
        if not text or not self._rules:
            return

        try:
            for regex, fmt in self._rules:
                try:
                    for match in regex.finditer(text):
                        start = match.start()
                        length = match.end() - start
                        if length > 0:
                            self.setFormat(start, length, fmt)
                except Exception:
                    continue
        except Exception:
            pass
