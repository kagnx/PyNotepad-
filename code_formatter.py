#!/usr/bin/env python3
"""
PyNotepad++ Kod Biçimlendirme Sistemi
"""


class CodeFormatter:
    def __init__(self):
        self.rules = {
            "python": {"indent": 4, "indent_char": " ", "max_line_length": 79, "brace_style": "allman"},
            "javascript": {"indent": 2, "indent_char": " ", "max_line_length": 80, "brace_style": "k&r"},
            "typescript": {"indent": 2, "indent_char": " ", "max_line_length": 80, "brace_style": "k&r"},
            "java": {"indent": 4, "indent_char": " ", "max_line_length": 100, "brace_style": "k&r"},
            "c": {"indent": 4, "indent_char": " ", "max_line_length": 80, "brace_style": "k&r"},
            "cpp": {"indent": 4, "indent_char": " ", "max_line_length": 100, "brace_style": "k&r"},
            "csharp": {"indent": 4, "indent_char": " ", "max_line_length": 120, "brace_style": "allman"},
            "go": {"indent": 0, "indent_char": "\t", "max_line_length": 80, "brace_style": "k&r"},
            "rust": {"indent": 4, "indent_char": " ", "max_line_length": 100, "brace_style": "k&r"},
            "ruby": {"indent": 2, "indent_char": " ", "max_line_length": 80, "brace_style": "ruby"},
            "php": {"indent": 4, "indent_char": " ", "max_line_length": 120, "brace_style": "k&r"},
            "sql": {"indent": 4, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
            "kotlin": {"indent": 4, "indent_char": " ", "max_line_length": 100, "brace_style": "k&r"},
            "swift": {"indent": 4, "indent_char": " ", "max_line_length": 80, "brace_style": "k&r"},
            "scala": {"indent": 2, "indent_char": " ", "max_line_length": 80, "brace_style": "k&r"},
            "lua": {"indent": 4, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
            "perl": {"indent": 4, "indent_char": " ", "max_line_length": 80, "brace_style": "k&r"},
            "r": {"indent": 2, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
            "julia": {"indent": 4, "indent_char": " ", "max_line_length": 80, "brace_style": "k&r"},
            "haskell": {"indent": 2, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
            "dart": {"indent": 2, "indent_char": " ", "max_line_length": 80, "brace_style": "k&r"},
            "elixir": {"indent": 2, "indent_char": " ", "max_line_length": 98, "brace_style": "none"},
            "matlab": {"indent": 4, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
            "bash": {"indent": 2, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
            "powershell": {"indent": 4, "indent_char": " ", "max_line_length": 120, "brace_style": "allman"},
            "assembly": {"indent": 0, "indent_char": "\t", "max_line_length": 80, "brace_style": "none"},
            "objectivec": {"indent": 4, "indent_char": " ", "max_line_length": 80, "brace_style": "k&r"},
            "html": {"indent": 2, "indent_char": " ", "max_line_length": 120, "brace_style": "none"},
            "css": {"indent": 2, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
            "xml": {"indent": 2, "indent_char": " ", "max_line_length": 120, "brace_style": "none"},
            "yaml": {"indent": 2, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
            "toml": {"indent": 4, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
            "dockerfile": {"indent": 0, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
            "markdown": {"indent": 0, "indent_char": " ", "max_line_length": 80, "brace_style": "none"},
        }

    def get_rules(self, lang):
        return self.rules.get(lang, {"indent": 4, "indent_char": " ", "max_line_length": 80, "brace_style": "k&r"})

    def format_code(self, code, lang):
        rules = self.get_rules(lang)
        lines = code.split('\n')
        formatted = []
        indent_level = 0
        indent_char = rules["indent_char"]
        indent_size = rules["indent"]

        for line in lines:
            stripped = line.strip()
            if not stripped:
                formatted.append('')
                continue

            # Parantez/keyword sonrası girinti artır
            if any(stripped.endswith(kw) for kw in ['{', ':', '(', '[']):
                formatted.append(indent_char * (indent_size * indent_level) + stripped)
                indent_level += 1
            # Parantez/keyword öncesi girinti azalt
            elif any(stripped.startswith(kw) for kw in ['}', ')', ']']):
                indent_level = max(0, indent_level - 1)
                formatted.append(indent_char * (indent_size * indent_level) + stripped)
            else:
                formatted.append(indent_char * (indent_size * indent_level) + stripped)

        return '\n'.join(formatted)
