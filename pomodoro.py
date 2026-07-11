#!/usr/bin/env python3
"""
PyNotepad++ Pomodoro Zamanlayıcı
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                            QPushButton, QComboBox, QProgressBar, QMessageBox)
from PyQt6.QtCore import Qt, QTimer


class PomodoroPanel(QWidget):
    def __init__(self, themes=None, parent=None):
        super().__init__(parent)

        self._themes = themes or {}
        layout = QVBoxLayout(self)

        title = QLabel("⏱️ Pomodoro Zamanlayıcı")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"font-size: 14px; font-weight: bold; padding: 5px;")
        layout.addWidget(title)

        # Mod seçici
        mode_row = QHBoxLayout()
        self._mode_combo = QComboBox()
        self._mode_combo.addItems(["Çalışma (25 dk)", "Kısa Mola (5 dk)", "Uzun Mola (15 dk)"])
        mode_label = QLabel("Mod:")
        mode_label.setFixedWidth(50)
        mode_row.addWidget(mode_label)
        mode_row.addWidget(self._mode_combo, stretch=1)
        layout.addLayout(mode_row)

        # Zamanlayıcı gösterimi
        self._time_label = QLabel("25:00")
        self._time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._time_label.setStyleSheet(f"font-size: 36px; font-weight: bold; padding: 10px;")
        layout.addWidget(self._time_label)

        # Kontrol butonları
        btn_row = QHBoxLayout()
        self._start_btn = QPushButton("▶ Başlat")
        self._pause_btn = QPushButton("⏸ Duraklat")
        self._reset_btn = QPushButton("↻ Sıfırla")

        for btn, handler in [
            (self._start_btn, self.start),
            (self._pause_btn, self.pause),
            (self._reset_btn, self.reset),
        ]:
            btn.clicked.connect(handler)

        btn_row.addWidget(self._start_btn)
        btn_row.addWidget(self._pause_btn)
        btn_row.addWidget(self._reset_btn)
        layout.addLayout(btn_row)

        # İlerleme çubuğu
        self._progress = QProgressBar()
        self._progress.setRange(0, 100)
        self._progress.setValue(0)
        self._progress.setTextVisible(False)
        layout.addWidget(self._progress)

        # Sayaç
        self._cycle_label = QLabel("Tamamlanan: 0 / 4")
        self._cycle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self._cycle_label)

        # Timer
        self._timer = QTimer()
        self._timer.timeout.connect(self._tick)

        self._modes = {
            "work": (25 * 60, "Çalışma"),
            "break": (5 * 60, "Kısa Mola"),
            "long_break": (15 * 60, "Uzun Mola"),
        }
        self._current_mode = "work"
        self._seconds_left = self._modes["work"][0]
        self._cycles_completed = 0

        self._mode_combo.currentIndexChanged.connect(self._on_mode_changed)

    def _on_mode_changed(self, index):
        modes_list = ["work", "break", "long_break"]
        if 0 <= index < len(modes_list):
            self._current_mode = modes_list[index]
            self.reset()

    def start(self):
        if not self._timer.isActive():
            self._timer.start(1000)

    def pause(self):
        if self._timer.isActive():
            self._timer.stop()

    def reset(self):
        self.pause()
        total = self._modes[self._current_mode][0]
        self._seconds_left = total
        self.update_display(total)

    def _tick(self):
        self._seconds_left -= 1

        if self._seconds_left <= 0:
            self._timer.stop()
            self.on_timer_finished()
            return

        self.update_display(self._seconds_left)

    def update_display(self, seconds):
        m = seconds // 60
        s = seconds % 60
        self._time_label.setText(f"{m:02d}:{s:02d}")

        total = self._modes[self._current_mode][0]
        pct = int((1 - seconds / total) * 100) if total > 0 else 0
        self._progress.setValue(pct)

    def on_timer_finished(self):
        try:
            QMessageBox.information(
                self, "⏰ Zaman Doldu!",
                f"{self._modes[self._current_mode][1]} bitti!"
            )
        except Exception:
            pass

        if self._current_mode == "work":
            self._cycles_completed += 1
            if self._cycles_completed % 4 == 0:
                self._current_mode = "long_break"
            else:
                self._current_mode = "break"
        elif self._current_mode in ("break", "long_break"):
            self._current_mode = "work"

        total = self._modes[self._current_mode][0]
        self._seconds_left = total
        self.update_display(total)
