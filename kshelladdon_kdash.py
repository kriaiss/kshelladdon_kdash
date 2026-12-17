import os
import json
import urllib.request
import subprocess
import calendar
import datetime
import objc
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
                             QFrame, QLabel, QPushButton, QScrollArea, 
                             QProgressBar, QInputDialog, QDialog, QApplication,
                             QLineEdit, QFileDialog, QDoubleSpinBox, QMenu,
                             QStyle, QStyleOption)
from PyQt6.QtCore import Qt, QTimer, QTime, QDate, QPoint, QThread, pyqtSignal
from PyQt6.QtGui import QPainter
from PyQt6.sip import isdeleted

def get_kdash_theme(is_dark):
    bg_card = "rgba(128, 128, 128, 40)"
    bg_card_edit = "rgba(128, 128, 128, 60)"
    border_card = "none"
    border_edit = "rgba(255, 255, 255, 60)" if is_dark else "rgba(0, 0, 0, 60)"
    text_primary = "#ffffff" if is_dark else "#000000"
    text_secondary = "rgba(255, 255, 255, 140)" if is_dark else "rgba(0, 0, 0, 140)"
    bar_bg = "rgba(128, 128, 128, 30)"
    btn_bg = "rgba(128, 128, 128, 35)"
    btn_hover = "rgba(128, 128, 128, 65)"
    edit_active_bg = "rgba(128, 128, 128, 70)"
    accent_bar = "#30d158"
    cpu_bar = "rgba(255, 255, 255, 180)" if is_dark else "rgba(0, 0, 0, 180)"
    scroll_handle = "rgba(255, 255, 255, 50)" if is_dark else "rgba(0, 0, 0, 50)"
    scroll_hover = "rgba(255, 255, 255, 75)" if is_dark else "rgba(0, 0, 0, 75)"
    menu_bg = "transparent"
    menu_border = "rgba(255, 255, 255, 30)" if is_dark else "rgba(0, 0, 0, 30)"
    menu_item_hover = "rgba(255, 255, 255, 20)" if is_dark else "rgba(0, 0, 0, 10)"

    return f"""
    QWidget#KDashRoot {{
        background: transparent;
    }}
    QScrollArea#KDashScroll {{
        background: transparent;
        border: none;
    }}
    QScrollArea#KDashScroll > QWidget > QWidget {{
        background: transparent;
    }}
    QWidget#KDashCanvas {{
        background: transparent;
    }}
    QScrollBar:horizontal {{
        border: none;
        background: transparent;
        height: 6px;
        margin: 0px 20px 0px 20px;
    }}
    QScrollBar::handle:horizontal {{
        background: {scroll_handle};
        border-radius: 3px;
        min-width: 30px;
    }}
    QScrollBar::handle:horizontal:hover {{
        background: {scroll_hover};
    }}
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
        width: 0px;
        background: none;
    }}
    QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{
        background: none;
    }}
    QScrollBar:vertical {{
        width: 0px;
        height: 0px;
    }}
    #WidgetCard, QFrame#WidgetCard {{
        background: {bg_card};
        border-radius: 12px;
        border: none;
    }}
    #WidgetCard[inEdit="true"], QFrame#WidgetCard[inEdit="true"] {{
        background: {bg_card_edit};
        border-radius: 12px;
        border: 1px dashed {border_edit};
    }}
    QWidget#CardEditBar {{
        background: rgba(128, 128, 128, 30);
        border-top-left-radius: 12px;
        border-top-right-radius: 12px;
        border-bottom: none;
    }}
    QLabel#CardTitle {{
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 9px;
        font-weight: bold;
    }}
    QPushButton#CardDelBtn {{
        color: #ff453a;
        background: rgba(255, 69, 58, 40);
        border-radius: 4px;
        padding: 1px 6px;
        font-size: 9px;
        font-weight: bold;
        border: none;
    }}
    QPushButton#CardDelBtn:hover {{
        background: rgba(255, 69, 58, 80);
    }}
    QPushButton#CardSettingsBtn {{
        color: {text_primary};
        background: {btn_bg};
        border-radius: 4px;
        padding: 1px 6px;
        font-size: 10px;
        border: none;
    }}
    QPushButton#CardSettingsBtn:hover {{
        background: {btn_hover};
    }}
    QLabel#ClockTimeLarge {{
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 28px;
        font-weight: bold;
    }}
    QLabel#ClockTimeSmall {{
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 19px;
        font-weight: bold;
    }}
    QLabel#ClockDateText {{
        color: {text_secondary};
        font-family: 'Menlo';
        font-size: 10px;
    }}
    QLabel#WeatherCityText {{
        color: {text_secondary};
        font-family: 'Menlo';
        font-size: 9px;
        font-weight: bold;
    }}
    QLabel#WeatherTempText {{
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 22px;
        font-weight: bold;
    }}
    QPushButton#WeatherCityBtn {{
        color: {text_secondary};
        background: {btn_bg};
        border-radius: 4px;
        padding: 0px 5px;
        font-family: 'Menlo';
        font-size: 9px;
        border: none;
        height: 14px;
    }}
    QPushButton#WeatherCityBtn:hover {{
        background: {btn_hover};
    }}
    QLabel#SysInfoLabel {{
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 10px;
    }}
    QProgressBar#SysInfoBarCPU {{
        background: {bar_bg};
        border-radius: 3px;
        border: none;
    }}
    QProgressBar#SysInfoBarCPU::chunk {{
        background: {cpu_bar};
        border-radius: 3px;
    }}
    QProgressBar#SysInfoBarRAM {{
        background: {bar_bg};
        border-radius: 3px;
        border: none;
    }}
    QProgressBar#SysInfoBarRAM::chunk {{
        background: {accent_bar};
        border-radius: 3px;
    }}
    QProgressBar#SysInfoBarDisk {{
        background: {bar_bg};
        border-radius: 3px;
        border: none;
    }}
    QProgressBar#SysInfoBarDisk::chunk {{
        background: #ff9f0a;
        border-radius: 3px;
    }}
    QLabel#WidgetHeaderLabel {{
        color: {text_secondary};
        font-family: 'Menlo';
        font-size: 9px;
        font-weight: bold;
    }}
    QPushButton#WidgetHeaderEditBtn {{
        color: {text_secondary};
        background: transparent;
        border-radius: 3px;
        font-family: 'Menlo';
        font-size: 10px;
        border: none;
        padding: 0px;
    }}
    QPushButton#WidgetHeaderEditBtn:hover {{
        color: {text_primary};
        background: {btn_hover};
    }}
    QLabel#BatteryVal {{
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 22px;
        font-weight: bold;
    }}
    QLabel#BatteryStatus {{
        color: {text_secondary};
        font-family: 'Menlo';
        font-size: 9px;
    }}
    QPushButton#TopHeaderBtn {{
        color: {text_primary};
        background: {btn_bg};
        border-radius: 7px;
        padding: 4px 10px;
        font-family: 'Menlo';
        font-size: 10px;
        border: none;
    }}
    QPushButton#TopHeaderBtn:hover {{
        background: {btn_hover};
    }}
    QPushButton#TopHeaderBtn[active="true"] {{
        background: {edit_active_bg};
        color: {text_primary};
        border: none;
    }}
    QPushButton#QuickLaunchBtn {{
        color: {text_primary};
        background: {btn_bg};
        border-radius: 6px;
        padding: 0px 6px;
        font-family: 'Menlo';
        font-size: 10px;
        border: none;
        height: 22px;
    }}
    QPushButton#QuickLaunchBtn:hover {{
        background: {btn_hover};
    }}
    QLabel#CalDayHeader {{
        color: {text_secondary};
        font-family: 'Menlo';
        font-size: 8px;
        font-weight: bold;
    }}
    QLabel#CalDayCell {{
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 9px;
    }}
    QLabel#CalDayCellToday {{
        color: {text_primary};
        background: {edit_active_bg};
        border-radius: 8px;
        font-family: 'Menlo';
        font-size: 9px;
        font-weight: bold;
    }}
    QLabel#TimerDisplay {{
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 18px;
        font-weight: bold;
    }}
    QPushButton#TimerBtn {{
        color: {text_primary};
        background: {btn_bg};
        border-radius: 4px;
        padding: 2px 6px;
        font-family: 'Menlo';
        font-size: 9px;
        border: none;
    }}
    QPushButton#TimerBtn:hover {{
        background: {btn_hover};
    }}
    QLineEdit#CalcDisplay {{
        background: transparent;
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 16px;
        font-weight: bold;
        border: none;
        border-bottom: 1px solid {border_card};
        padding: 2px;
    }}
    QPushButton#CalcBtn {{
        color: {text_primary};
        background: {btn_bg};
        border-radius: 6px;
        font-family: 'Menlo';
        font-size: 11px;
        font-weight: bold;
        border: none;
    }}
    QPushButton#CalcBtn:hover {{
        background: {btn_hover};
    }}
    QPushButton#CalcBtnOp {{
        color: #ff9f0a;
        background: {btn_bg};
        border-radius: 6px;
        font-family: 'Menlo';
        font-size: 12px;
        font-weight: bold;
        border: none;
    }}
    QPushButton#CalcBtnOp:hover {{
        background: {btn_hover};
    }}
    QPushButton#CalcBtnEqual {{
        color: {text_primary};
        background: {btn_hover};
        border-radius: 6px;
        font-family: 'Menlo';
        font-size: 12px;
        font-weight: bold;
        border: none;
    }}
    QPushButton#CalcBtnEqual:hover {{
        background: {btn_hover};
    }}
    QLabel#WorldClockCity {{
        color: {text_secondary};
        font-family: 'Menlo';
        font-size: 9px;
        font-weight: bold;
    }}
    QLabel#WorldClockTime {{
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 13px;
        font-weight: bold;
    }}
    QLabel#WorldClockPeriod {{
        color: {text_secondary};
        font-family: 'Menlo';
        font-size: 8px;
        margin-bottom: 1px;
    }}
    QScrollArea#TodoScroll {{
        background: transparent;
        border: none;
    }}
    QLabel#TodoEmptyLabel {{
        color: {text_secondary};
        font-family: 'Menlo';
        font-size: 10px;
        padding: 12px 0px;
    }}
    QLabel#TodoItemLabel {{
        color: {text_primary};
        font-family: 'Menlo';
        font-size: 10px;
    }}
    QPushButton#TodoCheckBtn {{
        background: {btn_bg};
        color: {text_primary};
        border-radius: 4px;
        border: 1px solid {border_edit};
        font-family: 'Menlo';
        font-size: 10px;
        font-weight: bold;
        padding: 0px;
    }}
    QPushButton#TodoCheckBtn:hover {{
        background: {btn_hover};
    }}
    QPushButton#TodoDelBtn {{
        background: transparent;
        color: {text_secondary};
        border-radius: 3px;
        font-family: 'Menlo';
        font-size: 12px;
        border: none;
        padding: 0px;
    }}
    QPushButton#TodoDelBtn:hover {{
        color: #ff453a;
        background: rgba(255, 69, 58, 40);
    }}
    QLineEdit#TodoInput {{
        background: {btn_bg};
        color: {text_primary};
        border-radius: 5px;
        padding: 2px 7px;
        font-family: 'Menlo';
        font-size: 10px;
        border: 1px solid transparent;
    }}
    QLineEdit#TodoInput:focus {{
        border: 1px solid {border_edit};
    }}
    QPushButton#TodoAddBtn {{
        background: {btn_bg};
        color: {text_primary};
        border-radius: 5px;
        font-family: 'Menlo';
        font-size: 13px;
        font-weight: bold;
        border: none;
    }}
    QPushButton#TodoAddBtn:hover {{
        background: {btn_hover};
    }}
    QMenu {{
        background-color: {menu_bg};
        color: {text_primary};
        border: 1px solid {menu_border};
        border-radius: 8px;
        padding: 5px;
        font-family: 'Menlo';
    }}
    QMenu::item {{
        padding: 6px 20px 6px 16px;
        background-color: transparent;
        color: {text_primary};
        border-radius: 4px;
        font-family: 'Menlo';
        font-size: 11px;
    }}
    QMenu::item:selected {{
        background-color: {menu_item_hover};
        color: {text_primary};
    }}
    QMenu::item:disabled {{
        color: {text_secondary};
    }}
    QMenu::separator {{
        height: 1px;
        background: {menu_border};
        margin: 4px 8px;
    }}
    """

DEFAULT_QUICKLAUNCH_APPS = [
    {"title": "terminal", "app": "Terminal"},
    {"title": "finder", "app": "Finder"},
    {"title": "settings", "app": "System Settings"},
    {"title": "activity", "app": "Activity Monitor"}
]

DEFAULT_WORLDCLOCK_CITIES = [
    {"name": "lon", "offset": 0},
    {"name": "nyc", "offset": -5},
    {"name": "tyo", "offset": 9}
]

def get_widget_dimensions(size_str):
    if size_str == "2x2":
        return 100, 100
    elif size_str == "2x4":
        return 100, 215
    elif size_str == "4x2":
        return 215, 100
    elif size_str == "4x4":
        return 215, 215
    return 215, 100

START_X = 20
START_Y = 15
COL_STEP = 115
ROW_STEP = 115
MAX_ROWS = 3

def get_widget_grid_span(size_str):
    if size_str == "2x2":
        return 1, 1
    elif size_str == "2x4":
        return 1, 2
    elif size_str == "4x2":
        return 2, 1
    elif size_str == "4x4":
        return 2, 2
    return 2, 1

def is_slot_free(occupied, col, row, span_cols, span_rows, exclude_id=None):
    if row < 0 or row + span_rows > MAX_ROWS or col < 0:
        return False
    for c in range(col, col + span_cols):
        for r in range(row, row + span_rows):
            existing = occupied.get((c, r))
            if existing is not None and existing != exclude_id:
                return False
    return True

def find_nearest_free_slot(occupied, target_col, target_row, span_cols, span_rows, exclude_id=None):
    if is_slot_free(occupied, target_col, target_row, span_cols, span_rows, exclude_id):
        return target_col, target_row
    max_c = max([c for (c, r) in occupied.keys()] or [0]) + span_cols + 2
    candidates = []
    for c in range(0, max_c + 8):
        for r in range(0, MAX_ROWS - span_rows + 1):
            if is_slot_free(occupied, c, r, span_cols, span_rows, exclude_id):
                dist = (c - target_col) ** 2 + ((r - target_row) * 1.5) ** 2
                candidates.append((dist, c, r))
    if candidates:
        candidates.sort(key=lambda item: (item[0], item[1], item[2]))
        return candidates[0][1], candidates[0][2]
    return target_col, 0

class WeatherThread(QThread):
    data_ready = pyqtSignal(str)

    def __init__(self, city):
        super().__init__()
        self.city = city
        self._alive = True

    def run(self):
        try:
            city_path = f"/{self.city}" if self.city else ""
            url = f"https://wttr.in{city_path}?format=%c+%t"
            req = urllib.request.Request(url, headers={'User-Agent': 'curl/7.68.0'})
            if not self._alive:
                return
            with urllib.request.urlopen(req, timeout=4) as response:
                res = response.read().decode('utf-8').strip()
                if self._alive and res and "Unknown" not in res:
                    self.data_ready.emit(res)
        except Exception:
            if self._alive:
                self.data_ready.emit("n/a")

    def stop(self):
        self._alive = False
        self.wait()

class ClockWidget2x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        self.config = config
        self.save_cb = save_cb
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(2)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.time_label = QLabel()
        self.time_label.setObjectName("ClockTimeSmall")
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time_label.setCursor(Qt.CursorShape.PointingHandCursor)

        self.date_label = QLabel()
        self.date_label.setObjectName("ClockDateText")
        self.date_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(self.time_label)
        layout.addWidget(self.date_label)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.toggle_format()
            event.accept()
            return
        super().mousePressEvent(event)

    def toggle_format(self):
        if hasattr(self, "tab") and self.tab and hasattr(self.tab, "toggle_clock_format"):
            self.tab.toggle_clock_format()
        else:
            cur = self.config.get("clock_24h", True)
            self.config["clock_24h"] = not cur
            if self.save_cb:
                self.save_cb()
            self.update_time()

    def get_context_menu_actions(self, menu):
        is_24 = self.config.get("clock_24h", True)
        lbl = "switch to 12h format" if is_24 else "switch to 24h format"
        act = menu.addAction(lbl)
        act.triggered.connect(self.toggle_format)
        return [act]

    def showEvent(self, event):
        super().showEvent(event)
        self.update_time()

    def update_time(self):
        if not self.isVisible() or (self.window() and not self.window().isVisible()):
            return
        is_24 = self.config.get("clock_24h", True)
        fmt = "HH:mm" if is_24 else "h:mm AP"
        self.time_label.setText(QTime.currentTime().toString(fmt))
        self.date_label.setText(QDate.currentDate().toString("MMM d").lower())

    def cleanup(self):
        if self.timer.isActive():
            self.timer.stop()

class ClockWidget4x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        self.config = config
        self.save_cb = save_cb
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(3)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.time_label = QLabel()
        self.time_label.setObjectName("ClockTimeLarge")
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time_label.setCursor(Qt.CursorShape.PointingHandCursor)

        self.date_label = QLabel()
        self.date_label.setObjectName("ClockDateText")
        self.date_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(self.time_label)
        layout.addWidget(self.date_label)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.toggle_format()
            event.accept()
            return
        super().mousePressEvent(event)

    def toggle_format(self):
        if hasattr(self, "tab") and self.tab and hasattr(self.tab, "toggle_clock_format"):
            self.tab.toggle_clock_format()
        else:
            cur = self.config.get("clock_24h", True)
            self.config["clock_24h"] = not cur
            if self.save_cb:
                self.save_cb()
            self.update_time()

    def get_context_menu_actions(self, menu):
        is_24 = self.config.get("clock_24h", True)
        lbl = "switch to 12h format" if is_24 else "switch to 24h format"
        act = menu.addAction(lbl)
        act.triggered.connect(self.toggle_format)
        return [act]

    def showEvent(self, event):
        super().showEvent(event)
        self.update_time()

    def update_time(self):
        if not self.isVisible() or (self.window() and not self.window().isVisible()):
            return
        is_24 = self.config.get("clock_24h", True)
        fmt = "HH:mm:ss" if is_24 else "h:mm:ss AP"
        self.time_label.setText(QTime.currentTime().toString(fmt))
        self.date_label.setText(QDate.currentDate().toString("dddd, MMMM d").lower())

    def cleanup(self):
        if self.timer.isActive():
            self.timer.stop()

class WeatherWidget4x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        self.config = config
        self.save_cb = save_cb

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(2)

        top_layout = QHBoxLayout()
        top_layout.setContentsMargins(0, 0, 0, 0)

        city_name = self.config.get("weather_city") or "location"
        self.city_label = QLabel(city_name.lower())
        self.city_label.setObjectName("WeatherCityText")
        self.city_label.setFixedHeight(14)
        top_layout.addWidget(self.city_label)
        top_layout.addStretch()

        self.edit_btn = QPushButton("edit")
        self.edit_btn.setObjectName("WeatherCityBtn")
        self.edit_btn.setFixedHeight(14)
        self.edit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.edit_btn.clicked.connect(self.prompt_city)
        top_layout.addWidget(self.edit_btn)
        layout.addLayout(top_layout)

        layout.addStretch()

        self.weather_label = QLabel("...")
        self.weather_label.setObjectName("WeatherTempText")
        self.weather_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.weather_label)

        layout.addStretch()

        self.worker = None
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_weather)
        self.timer.start(900000)
        self.refresh_weather()

    def prompt_city(self):
        city, ok = QInputDialog.getText(self, "weather location", "city name:", text=self.config.get("weather_city", ""))
        if ok:
            self.config["weather_city"] = city.strip()
            self.city_label.setText(self.config["weather_city"] or "location")
            if self.save_cb:
                self.save_cb()
            self.refresh_weather()

    def refresh_weather(self):
        if self.worker and self.worker.isRunning():
            return
        city = self.config.get("weather_city", "")
        worker = WeatherThread(city)
        self.worker = worker
        worker.data_ready.connect(self.on_weather_data)
        def _clear_worker(w=worker):
            if self.worker is w:
                self.worker = None
            try:
                w.deleteLater()
            except Exception:
                pass
        worker.finished.connect(_clear_worker)
        worker.start()

    def on_weather_data(self, data):
        self.weather_label.setText(data)

    def cleanup(self):
        if self.timer.isActive():
            self.timer.stop()
        if self.worker:
            try:
                self.worker.data_ready.disconnect()
            except Exception:
                pass
            if self.worker.isRunning():
                self.worker.stop()
            self.worker.deleteLater()
            self.worker = None

class SysInfoWidget2x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        self.last_cpu_times = None
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(2)

        header = QLabel("sysinfo")
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        layout.addWidget(header)
        layout.addStretch()

        cpu_row = QHBoxLayout()
        cpu_row.setContentsMargins(0, 0, 0, 0)
        cpu_title = QLabel("cpu")
        cpu_title.setObjectName("SysInfoLabel")
        self.cpu_label = QLabel("0%")
        self.cpu_label.setObjectName("SysInfoLabel")
        cpu_row.addWidget(cpu_title)
        cpu_row.addStretch()
        cpu_row.addWidget(self.cpu_label)
        layout.addLayout(cpu_row)

        self.cpu_bar = QProgressBar()
        self.cpu_bar.setObjectName("SysInfoBarCPU")
        self.cpu_bar.setTextVisible(False)
        self.cpu_bar.setRange(0, 100)
        self.cpu_bar.setFixedHeight(4)
        layout.addWidget(self.cpu_bar)

        layout.addSpacing(3)

        ram_row = QHBoxLayout()
        ram_row.setContentsMargins(0, 0, 0, 0)
        ram_title = QLabel("ram")
        ram_title.setObjectName("SysInfoLabel")
        self.ram_label = QLabel("0%")
        self.ram_label.setObjectName("SysInfoLabel")
        ram_row.addWidget(ram_title)
        ram_row.addStretch()
        ram_row.addWidget(self.ram_label)
        layout.addLayout(ram_row)

        self.ram_bar = QProgressBar()
        self.ram_bar.setObjectName("SysInfoBarRAM")
        self.ram_bar.setTextVisible(False)
        self.ram_bar.setRange(0, 100)
        self.ram_bar.setFixedHeight(4)
        layout.addWidget(self.ram_bar)
        layout.addStretch()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_stats)
        self.timer.start(2000)
        self.refresh_stats()

    def showEvent(self, event):
        super().showEvent(event)
        QTimer.singleShot(220, self.refresh_stats)

    def refresh_stats(self):
        if not self.isVisible() or (self.window() and not self.window().isVisible()):
            return
        try:
            import psutil
            cur_cpu = psutil.cpu_times()
            if hasattr(self, 'last_cpu_times') and self.last_cpu_times is not None:
                delta_total = sum(cur_cpu) - sum(self.last_cpu_times)
                delta_idle = (cur_cpu.idle + getattr(cur_cpu, 'iowait', 0.0)) - (self.last_cpu_times.idle + getattr(self.last_cpu_times, 'iowait', 0.0))
                cpu = int(max(0.0, min(100.0, ((delta_total - delta_idle) / delta_total) * 100))) if delta_total > 0 else 0
            else:
                cpu = 0
            self.last_cpu_times = cur_cpu

            ram = int(psutil.virtual_memory().percent)
            self.cpu_label.setText(f"{cpu}%")
            self.cpu_bar.setValue(cpu)
            self.ram_label.setText(f"{ram}%")
            self.ram_bar.setValue(ram)
        except Exception:
            self.cpu_label.setText("n/a")
            self.ram_label.setText("n/a")

    def cleanup(self):
        if self.timer.isActive():
            self.timer.stop()

class SysInfoFullWidget4x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        self.last_cpu_times = None
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(3)

        header = QLabel("sysinfo")
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        layout.addWidget(header)
        layout.addStretch()

        cpu_layout = QHBoxLayout()
        self.cpu_label = QLabel("cpu 0%")
        self.cpu_label.setObjectName("SysInfoLabel")
        self.cpu_bar = QProgressBar()
        self.cpu_bar.setObjectName("SysInfoBarCPU")
        self.cpu_bar.setTextVisible(False)
        self.cpu_bar.setRange(0, 100)
        self.cpu_bar.setFixedHeight(4)
        cpu_layout.addWidget(self.cpu_label)
        cpu_layout.addWidget(self.cpu_bar)
        layout.addLayout(cpu_layout)

        ram_layout = QHBoxLayout()
        self.ram_label = QLabel("ram 0%")
        self.ram_label.setObjectName("SysInfoLabel")
        self.ram_bar = QProgressBar()
        self.ram_bar.setObjectName("SysInfoBarRAM")
        self.ram_bar.setTextVisible(False)
        self.ram_bar.setRange(0, 100)
        self.ram_bar.setFixedHeight(4)
        ram_layout.addWidget(self.ram_label)
        ram_layout.addWidget(self.ram_bar)
        layout.addLayout(ram_layout)

        disk_layout = QHBoxLayout()
        self.disk_label = QLabel("disk 0%")
        self.disk_label.setObjectName("SysInfoLabel")
        self.disk_bar = QProgressBar()
        self.disk_bar.setObjectName("SysInfoBarDisk")
        self.disk_bar.setTextVisible(False)
        self.disk_bar.setRange(0, 100)
        self.disk_bar.setFixedHeight(4)
        disk_layout.addWidget(self.disk_label)
        disk_layout.addWidget(self.disk_bar)
        layout.addLayout(disk_layout)
        layout.addStretch()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_stats)
        self.timer.start(2000)
        self.refresh_stats()

    def showEvent(self, event):
        super().showEvent(event)
        QTimer.singleShot(220, self.refresh_stats)

    def refresh_stats(self):
        if not self.isVisible() or (self.window() and not self.window().isVisible()):
            return
        try:
            import psutil
            import shutil
            cur_cpu = psutil.cpu_times()
            if hasattr(self, 'last_cpu_times') and self.last_cpu_times is not None:
                delta_total = sum(cur_cpu) - sum(self.last_cpu_times)
                delta_idle = (cur_cpu.idle + getattr(cur_cpu, 'iowait', 0.0)) - (self.last_cpu_times.idle + getattr(self.last_cpu_times, 'iowait', 0.0))
                cpu = int(max(0.0, min(100.0, ((delta_total - delta_idle) / delta_total) * 100))) if delta_total > 0 else 0
            else:
                cpu = 0
            self.last_cpu_times = cur_cpu

            ram = int(psutil.virtual_memory().percent)
            disk_info = shutil.disk_usage(os.path.expanduser('~'))
            disk = int((disk_info.used / disk_info.total) * 100)
            self.cpu_label.setText(f"cpu {cpu}%")
            self.cpu_bar.setValue(cpu)
            self.ram_label.setText(f"ram {ram}%")
            self.ram_bar.setValue(ram)
            self.disk_label.setText(f"disk {disk}%")
            self.disk_bar.setValue(disk)
        except Exception:
            self.cpu_label.setText("cpu n/a")
            self.ram_label.setText("ram n/a")
            self.disk_label.setText("disk n/a")

    def cleanup(self):
        if self.timer.isActive():
            self.timer.stop()

class BatteryWidget2x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(2)

        header = QLabel("battery")
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        layout.addWidget(header)
        layout.addStretch()

        self.pct_label = QLabel("--%")
        self.pct_label.setObjectName("BatteryVal")
        self.pct_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.pct_label)

        self.bar = QProgressBar()
        self.bar.setObjectName("SysInfoBarRAM")
        self.bar.setTextVisible(False)
        self.bar.setRange(0, 100)
        self.bar.setFixedHeight(4)
        layout.addWidget(self.bar)

        self.status_label = QLabel("battery")
        self.status_label.setObjectName("BatteryStatus")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.status_label)
        layout.addStretch()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_battery)
        self.timer.start(5000)
        self.refresh_battery()

    def showEvent(self, event):
        super().showEvent(event)
        QTimer.singleShot(220, self.refresh_battery)

    def refresh_battery(self):
        if not self.isVisible() or (self.window() and not self.window().isVisible()):
            return
        try:
            import psutil
            b = psutil.sensors_battery()
            if b:
                pct = int(b.percent)
                self.pct_label.setText(f"{pct}%")
                self.bar.setValue(pct)
                self.status_label.setText("charging" if b.power_plugged else "discharging")
            else:
                self.pct_label.setText("ac")
                self.bar.setValue(100)
                self.status_label.setText("connected")
        except Exception:
            self.pct_label.setText("pwr")
            self.bar.setValue(100)
            self.status_label.setText("power")

    def cleanup(self):
        if self.timer.isActive():
            self.timer.stop()

class StorageWidget2x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(2)

        header = QLabel("storage")
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        layout.addWidget(header)
        layout.addStretch()

        self.free_label = QLabel("0 gb")
        self.free_label.setObjectName("BatteryVal")
        self.free_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.free_label)

        self.bar = QProgressBar()
        self.bar.setObjectName("SysInfoBarDisk")
        self.bar.setTextVisible(False)
        self.bar.setRange(0, 100)
        self.bar.setFixedHeight(4)
        layout.addWidget(self.bar)

        self.status = QLabel("free space")
        self.status.setObjectName("BatteryStatus")
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.status)
        layout.addStretch()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_storage)
        self.timer.start(10000)
        self.refresh_storage()

    def showEvent(self, event):
        super().showEvent(event)
        QTimer.singleShot(220, self.refresh_storage)

    def refresh_storage(self):
        if not self.isVisible() or (self.window() and not self.window().isVisible()):
            return
        try:
            import shutil
            disk_info = shutil.disk_usage(os.path.expanduser('~'))
            free_gb = int(disk_info.free / (1024 ** 3))
            percent = int((disk_info.used / disk_info.total) * 100)
            self.free_label.setText(f"{free_gb}gb")
            self.bar.setValue(percent)
            self.status.setText("free space")
        except Exception:
            self.free_label.setText("n/a")

    def cleanup(self):
        if self.timer.isActive():
            self.timer.stop()

class QuickLaunchWidget4x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        self.config = config
        self.save_cb = save_cb
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(10, 10, 10, 10)
        self.layout.setSpacing(4)

        header_row = QHBoxLayout()
        header_row.setContentsMargins(0, 0, 0, 0)
        header = QLabel("quick launch")
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        header_row.addWidget(header)
        header_row.addStretch()

        self.edit_btn = QPushButton("✎")
        self.edit_btn.setObjectName("WidgetHeaderEditBtn")
        self.edit_btn.setFixedSize(14, 14)
        self.edit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.edit_btn.clicked.connect(self.open_settings)
        header_row.addWidget(self.edit_btn)
        self.layout.addLayout(header_row)
        self.layout.addStretch()

        self.grid = QGridLayout()
        self.grid.setSpacing(5)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setColumnStretch(0, 1)
        self.grid.setColumnStretch(1, 1)
        self.layout.addLayout(self.grid)
        self.layout.addStretch()

        self.rebuild_buttons()

    def rebuild_buttons(self):
        while self.grid.count():
            item = self.grid.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        apps = self.config.get("quicklaunch_apps", DEFAULT_QUICKLAUNCH_APPS)
        for i, app_data in enumerate(apps[:4]):
            r = i // 2
            c = i % 2
            title = app_data.get("title", f"app {i+1}")
            app_name = app_data.get("app", "Terminal")
            btn = QPushButton(title)
            btn.setObjectName("QuickLaunchBtn")
            btn.setFixedHeight(22)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda ch, a=app_name: self.open_app(a))
            self.grid.addWidget(btn, r, c)

    def open_settings(self):
        dialog = QuickLaunchConfigDialog(self, self.config, self.on_settings_saved)
        dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        dialog.exec()

    def on_settings_saved(self):
        if self.save_cb:
            self.save_cb()
        self.rebuild_buttons()

    def get_context_menu_actions(self, menu):
        act = menu.addAction("configure shortcuts...")
        act.triggered.connect(self.open_settings)
        return [act]

    def open_app(self, app_name):
        try:
            if app_name.endswith(".app") or "/" in app_name:
                subprocess.Popen(["open", app_name])
            else:
                subprocess.Popen(["open", "-a", app_name])
        except Exception as e:
            print(f"kdash: error launching {app_name}: {e}")

class CalendarWidget4x4(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(4)

        now = datetime.datetime.now()
        header = QLabel(now.strftime("%B %Y").lower())
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        layout.addWidget(header)

        grid = QGridLayout()
        grid.setSpacing(2)
        grid.setContentsMargins(0, 0, 0, 0)
        for c in range(7):
            grid.setColumnStretch(c, 1)

        days_headers = ["mo", "tu", "we", "th", "fr", "sa", "su"]
        for col_idx, day_name in enumerate(days_headers):
            lbl = QLabel(day_name)
            lbl.setObjectName("CalDayHeader")
            lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            grid.addWidget(lbl, 0, col_idx)

        cal = calendar.monthcalendar(now.year, now.month)
        today = now.day

        for r_idx, week in enumerate(cal[:5]):
            for c_idx, day_num in enumerate(week):
                if day_num == 0:
                    lbl = QLabel("")
                else:
                    lbl = QLabel(str(day_num))
                    lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
                    if day_num == today:
                        lbl.setObjectName("CalDayCellToday")
                    else:
                        lbl.setObjectName("CalDayCell")
                grid.addWidget(lbl, r_idx + 1, c_idx)

        layout.addLayout(grid)

class TimerWidget2x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(2)

        header = QLabel("timer")
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        layout.addWidget(header)
        layout.addStretch()

        self.display = QLabel("00:00")
        self.display.setObjectName("TimerDisplay")
        self.display.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.display)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(4)
        btn_row.setContentsMargins(0, 0, 0, 0)
        self.toggle_btn = QPushButton("start")
        self.toggle_btn.setObjectName("TimerBtn")
        self.toggle_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.toggle_btn.clicked.connect(self.toggle_run)

        self.reset_btn = QPushButton("reset")
        self.reset_btn.setObjectName("TimerBtn")
        self.reset_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.reset_btn.clicked.connect(self.reset_timer)

        btn_row.addWidget(self.toggle_btn)
        btn_row.addWidget(self.reset_btn)
        layout.addLayout(btn_row)
        layout.addStretch()

        self.elapsed = 0
        self.is_running = False
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)

    def toggle_run(self):
        self.is_running = not self.is_running
        if self.is_running:
            self.toggle_btn.setText("pause")
            self.timer.start(1000)
        else:
            self.toggle_btn.setText("start")
            self.timer.stop()

    def reset_timer(self):
        self.timer.stop()
        self.is_running = False
        self.elapsed = 0
        self.toggle_btn.setText("start")
        self.display.setText("00:00")

    def tick(self):
        self.elapsed += 1
        mins = self.elapsed // 60
        secs = self.elapsed % 60
        self.display.setText(f"{mins:02d}:{secs:02d}")

    def cleanup(self):
        if self.timer.isActive():
            self.timer.stop()

class CalculatorWidget4x4(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(3)

        header = QLabel("calculator")
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        layout.addWidget(header)

        self.display = QLineEdit()
        self.display.setObjectName("CalcDisplay")
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setText("0")
        self.display.setFixedHeight(22)
        layout.addWidget(self.display)

        grid = QGridLayout()
        grid.setSpacing(3)
        grid.setContentsMargins(0, 0, 0, 0)
        for c in range(4):
            grid.setColumnStretch(c, 1)

        buttons = [
            ("c", 0, 0, "op"), ("(", 0, 1, "op"), (")", 0, 2, "op"), ("/", 0, 3, "op"),
            ("7", 1, 0, "num"), ("8", 1, 1, "num"), ("9", 1, 2, "num"), ("*", 1, 3, "op"),
            ("4", 2, 0, "num"), ("5", 2, 1, "num"), ("6", 2, 2, "num"), ("-", 2, 3, "op"),
            ("1", 3, 0, "num"), ("2", 3, 1, "num"), ("3", 3, 2, "num"), ("+", 3, 3, "op"),
            ("0", 4, 0, "num"), (".", 4, 1, "num"), ("del", 4, 2, "op"), ("=", 4, 3, "eq")
        ]

        for text, r, c, kind in buttons:
            btn = QPushButton(text)
            if kind == "eq":
                btn.setObjectName("CalcBtnEqual")
            elif kind == "op":
                btn.setObjectName("CalcBtnOp")
            else:
                btn.setObjectName("CalcBtn")
            btn.setFixedHeight(22)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda ch, t=text: self.on_button(t))
            grid.addWidget(btn, r, c)

        layout.addLayout(grid)

    def on_button(self, text):
        curr = self.display.text()
        if text == "c":
            self.display.setText("0")
        elif text == "del":
            new_text = curr[:-1] if len(curr) > 1 else "0"
            self.display.setText(new_text)
        elif text == "=":
            allowed_chars = set("0123456789+-*/.() ")
            if not all(c in allowed_chars for c in curr):
                self.display.setText("err")
                return
            try:
                val = eval(curr, {"__builtins__": None}, {})
                if isinstance(val, float):
                    res = f"{val:.4f}".rstrip("0").rstrip(".")
                else:
                    res = str(val)
                self.display.setText(res)
            except Exception:
                self.display.setText("err")
        else:
            if curr == "0" or curr == "err":
                self.display.setText(text)
            else:
                self.display.setText(curr + text)

class NowPlayingThread(QThread):
    data_ready = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self._alive = True
        self.proc = None

    def run(self):
        try:
            cli = "/opt/homebrew/bin/nowplaying-cli"
            if not os.path.exists(cli):
                import shutil
                cli = shutil.which("nowplaying-cli") or "nowplaying-cli"
            cmd = [cli, "get", "artist", "title"]
            if not self._alive:
                return
            self.proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            try:
                stdout_data, _ = self.proc.communicate(timeout=5)
            except Exception:
                if self.proc:
                    try:
                        self.proc.kill()
                    except Exception:
                        pass
                stdout_data = b""
            if not self._alive:
                return
            output = stdout_data.decode("utf-8").splitlines()
            if self._alive and len(output) >= 2:
                artist, title = output[0].strip(), output[1].strip()
                artist_val = artist if artist != "null" and artist else ""
                title_val = title if title != "null" and title else ""
                if artist_val and title_val:
                    text = f"♪ {artist_val} - {title_val}"
                elif title_val:
                    text = f"♪ {title_val}"
                elif artist_val:
                    text = f"♪ {artist_val}"
                else:
                    text = ""
                if text:
                    self.data_ready.emit((text[:57] + '..') if len(text) > 60 else text)
                    return
            elif self._alive and len(output) == 1:
                val = output[0].strip()
                if val and val != "null":
                    text = f"♪ {val}"
                    self.data_ready.emit((text[:57] + '..') if len(text) > 60 else text)
                    return
            if self._alive:
                self.data_ready.emit("")
        except Exception:
            if self._alive:
                self.data_ready.emit("")
        finally:
            self.proc = None

    def stop(self):
        self._alive = False
        if self.proc and self.proc.poll() is None:
            try:
                self.proc.terminate()
                self.proc.kill()
            except Exception:
                pass
        self.wait()

class NowPlayingWidget4x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(2)

        header = QLabel("now playing")
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        layout.addWidget(header)
        layout.addStretch()

        self.track_label = QLabel("idle")
        self.track_label.setObjectName("ClockDateText")
        self.track_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.track_label)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(6)
        btn_row.setContentsMargins(0, 0, 0, 0)
        self.btn_prev = QPushButton("prev")
        self.btn_prev.setObjectName("TimerBtn")
        self.btn_prev.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_prev.clicked.connect(lambda: self.run_media_cmd("previous"))

        self.btn_play = QPushButton("play/pause")
        self.btn_play.setObjectName("TimerBtn")
        self.btn_play.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_play.clicked.connect(lambda: self.run_media_cmd("togglePlayPause"))

        self.btn_next = QPushButton("next")
        self.btn_next.setObjectName("TimerBtn")
        self.btn_next.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_next.clicked.connect(lambda: self.run_media_cmd("next"))

        btn_row.addStretch()
        btn_row.addWidget(self.btn_prev)
        btn_row.addWidget(self.btn_play)
        btn_row.addWidget(self.btn_next)
        btn_row.addStretch()
        layout.addLayout(btn_row)
        layout.addStretch()

        self.music_worker = NowPlayingThread()
        self.music_worker.data_ready.connect(self.on_music_data)
        self._media_cmd_workers = []

        self.music_timer = QTimer(self)
        self.music_timer.timeout.connect(self.fetch_music)
        self.music_timer.start(5000)
        self.fetch_music()

    def showEvent(self, event):
        super().showEvent(event)
        QTimer.singleShot(220, self.fetch_music)

    def fetch_music(self):
        if not self.isVisible() or (self.window() and not self.window().isVisible()):
            return
        if not self.music_worker.isRunning():
            self.music_worker.start()

    def on_music_data(self, text):
        if text:
            clean = text.lower()
            if len(clean) > 28:
                clean = clean[:26] + ".."
            self.track_label.setText(clean)
        else:
            self.track_label.setText("idle")

    def run_media_cmd(self, action):
        class MediaCmdWorker(QThread):
            finished_cmd = pyqtSignal()

            def __init__(self, cmd_action):
                super().__init__()
                self.cmd_action = cmd_action

            def run(self):
                cli = "/opt/homebrew/bin/nowplaying-cli"
                if not os.path.exists(cli):
                    import shutil
                    cli = shutil.which("nowplaying-cli") or "nowplaying-cli"
                try:
                    res = subprocess.run([cli, self.cmd_action], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=2)
                    if res.returncode == 0:
                        self.finished_cmd.emit()
                        return
                except Exception:
                    pass

                osascript_map = {
                    "previous": ("previous track", "previous track"),
                    "togglePlayPause": ("playpause", "playpause"),
                    "next": ("next track", "next track")
                }
                sp_cmd, mu_cmd = osascript_map.get(self.cmd_action, ("playpause", "playpause"))
                try:
                    subprocess.Popen(["osascript", "-e", f'tell application "Spotify" to {sp_cmd}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    subprocess.Popen(["osascript", "-e", f'tell application "Music" to {mu_cmd}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                except Exception:
                    pass
                self.finished_cmd.emit()

        worker = MediaCmdWorker(action)
        self._media_cmd_workers.append(worker)

        def _on_media_done():
            if worker in self._media_cmd_workers:
                self._media_cmd_workers.remove(worker)
            worker.deleteLater()
            QTimer.singleShot(350, self.fetch_music)

        worker.finished_cmd.connect(_on_media_done)
        worker.start()

    def cleanup(self):
        if hasattr(self, "music_timer") and self.music_timer.isActive():
            self.music_timer.stop()
        if hasattr(self, "music_worker") and self.music_worker:
            try:
                self.music_worker.data_ready.disconnect()
            except Exception:
                pass
            self.music_worker.stop()
            self.music_worker.deleteLater()

class TodoLineEdit(QLineEdit):
    def mousePressEvent(self, event):
        win = self.window()
        if win and hasattr(win, "request_keyboard_focus"):
            win.request_keyboard_focus()
        self.setFocus()
        super().mousePressEvent(event)

    def focusInEvent(self, event):
        win = self.window()
        if win and hasattr(win, "request_keyboard_focus"):
            win.request_keyboard_focus()
        super().focusInEvent(event)

    def focusOutEvent(self, event):
        win = self.window()
        if win and hasattr(win, "release_keyboard_focus"):
            win.release_keyboard_focus()
        super().focusOutEvent(event)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.clearFocus()
            win = self.window()
            if win and hasattr(win, "release_keyboard_focus"):
                win.release_keyboard_focus(force=True)
            event.accept()
            return
        super().keyPressEvent(event)

class TodoWidget4x4(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        self.config = config
        self.save_cb = save_cb
        self.items = self.config.get("todo_items", [
            {"text": "review code", "done": False},
            {"text": "submit update", "done": True}
        ])

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(4)

        header = QLabel("todo")
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        layout.addWidget(header)

        self.scroll = QScrollArea()
        self.scroll.setObjectName("TodoScroll")
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.scroll.viewport().setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.scroll.viewport().setAutoFillBackground(False)
        self.scroll.viewport().setStyleSheet("background: transparent;")
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

        self.scroll_content = QWidget()
        self.scroll_content.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.scroll_content.setStyleSheet("background: transparent;")
        self.list_layout = QVBoxLayout(self.scroll_content)
        self.list_layout.setSpacing(4)
        self.list_layout.setContentsMargins(0, 0, 0, 0)
        self.list_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.scroll.setWidget(self.scroll_content)
        layout.addWidget(self.scroll, 1)

        input_row = QHBoxLayout()
        input_row.setSpacing(4)
        input_row.setContentsMargins(0, 0, 0, 0)

        self.input_field = TodoLineEdit()
        self.input_field.setObjectName("TodoInput")
        self.input_field.setFixedHeight(24)
        self.input_field.setPlaceholderText("add task...")
        self.input_field.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.input_field.setAttribute(Qt.WidgetAttribute.WA_MacShowFocusRect, False)
        self.input_field.returnPressed.connect(self.add_item)
        input_row.addWidget(self.input_field)

        self.add_btn = QPushButton("+")
        self.add_btn.setObjectName("TodoAddBtn")
        self.add_btn.setFixedSize(24, 24)
        self.add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_btn.clicked.connect(self.add_item)
        input_row.addWidget(self.add_btn)

        layout.addLayout(input_row, 0)

        self.render_items()

    def mousePressEvent(self, event):
        super().mousePressEvent(event)

    def render_items(self):
        while self.list_layout.count():
            item = self.list_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        if not self.items:
            empty_lbl = QLabel("no tasks yet")
            empty_lbl.setObjectName("TodoEmptyLabel")
            empty_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.list_layout.addWidget(empty_lbl)
            return

        for idx, it in enumerate(self.items):
            row = QHBoxLayout()
            row.setSpacing(5)
            row.setContentsMargins(2, 1, 2, 1)

            btn = QPushButton("✓" if it.get("done") else "")
            btn.setObjectName("TodoCheckBtn")
            btn.setFixedSize(18, 18)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda ch, i=idx: self.toggle_item(i))

            lbl = QLabel(it.get("text", ""))
            lbl.setObjectName("TodoItemLabel")
            if it.get("done"):
                try:
                    import AppKit
                    defaults = AppKit.NSUserDefaults.standardUserDefaults()
                    is_dark = defaults.stringForKey_("AppleInterfaceStyle") == "Dark" if defaults else True
                except Exception:
                    is_dark = True
                done_color = "rgba(255, 255, 255, 100)" if is_dark else "rgba(0, 0, 0, 100)"
                lbl.setStyleSheet(f"color: {done_color}; text-decoration: line-through;")
            row.addWidget(btn)
            row.addWidget(lbl, 1)

            del_btn = QPushButton("×")
            del_btn.setObjectName("TodoDelBtn")
            del_btn.setFixedSize(16, 16)
            del_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            del_btn.clicked.connect(lambda ch, i=idx: self.remove_item(i))
            row.addWidget(del_btn)

            w = QWidget()
            w.setStyleSheet("background: transparent;")
            w.setLayout(row)
            self.list_layout.addWidget(w)

    def toggle_item(self, idx):
        if 0 <= idx < len(self.items):
            self.items[idx]["done"] = not self.items[idx]["done"]
            self.save()
            self.render_items()

    def remove_item(self, idx):
        if 0 <= idx < len(self.items):
            self.items.pop(idx)
            self.save()
            self.render_items()

    def add_item(self):
        text = self.input_field.text().strip()
        if text:
            self.items.append({"text": text, "done": False})
            self.input_field.clear()
            self.save()
            self.render_items()
            self.input_field.clearFocus()
            win = self.window()
            if win and hasattr(win, "release_keyboard_focus"):
                win.release_keyboard_focus(force=True)

    def save(self):
        self.config["todo_items"] = self.items
        if self.save_cb:
            self.save_cb()

class WorldClockWidget4x2(QWidget):
    def __init__(self, ktools, config, save_cb=None):
        super().__init__()
        self.config = config
        self.save_cb = save_cb
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(10, 10, 10, 10)
        self.layout.setSpacing(2)

        header_row = QHBoxLayout()
        header_row.setContentsMargins(0, 0, 0, 0)
        header = QLabel("world clock")
        header.setObjectName("WidgetHeaderLabel")
        header.setFixedHeight(14)
        header_row.addWidget(header)
        header_row.addStretch()

        self.edit_btn = QPushButton("✎")
        self.edit_btn.setObjectName("WidgetHeaderEditBtn")
        self.edit_btn.setFixedSize(14, 14)
        self.edit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.edit_btn.clicked.connect(self.open_settings)
        header_row.addWidget(self.edit_btn)
        self.layout.addLayout(header_row)
        self.layout.addStretch()

        self.cities_layout = QHBoxLayout()
        self.cities_layout.setSpacing(6)
        self.cities_layout.setContentsMargins(0, 0, 0, 0)
        self.layout.addLayout(self.cities_layout)
        self.layout.addStretch()

        self.time_labels = []
        self.rebuild_cities()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_clocks)
        self.timer.start(1000)
        self.update_clocks()

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.open_settings()
            event.accept()
            return
        super().mouseDoubleClickEvent(event)

    def toggle_format(self):
        if hasattr(self, "tab") and self.tab and hasattr(self.tab, "toggle_clock_format"):
            self.tab.toggle_clock_format()
        else:
            cur = self.config.get("clock_24h", True)
            self.config["clock_24h"] = not cur
            if self.save_cb:
                self.save_cb()
            self.update_clocks()

    def rebuild_cities(self):
        if hasattr(self, "timer") and self.timer.isActive():
            self.timer.stop()
        while self.cities_layout.count():
            item = self.cities_layout.takeAt(0)
            w = item.widget()
            if w:
                w.setParent(None)
                w.deleteLater()

        self.time_labels = []
        cities = self.config.get("worldclock_cities", DEFAULT_WORLDCLOCK_CITIES)[:4]
        for city in cities:
            name = city.get("name", "city")
            col_widget = QWidget()
            col = QVBoxLayout(col_widget)
            col.setContentsMargins(0, 0, 0, 0)
            col.setSpacing(0)
            c_lbl = QLabel(name)
            c_lbl.setObjectName("WorldClockCity")
            c_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

            time_row = QHBoxLayout()
            time_row.setSpacing(2)
            time_row.setContentsMargins(0, 0, 0, 0)
            time_row.setAlignment(Qt.AlignmentFlag.AlignCenter)

            t_lbl = QLabel("--:--")
            t_lbl.setObjectName("WorldClockTime")
            t_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            t_lbl.setCursor(Qt.CursorShape.PointingHandCursor)
            t_lbl.mousePressEvent = lambda e: self.toggle_format()
            time_row.addWidget(t_lbl)

            p_lbl = QLabel("")
            p_lbl.setObjectName("WorldClockPeriod")
            p_lbl.setAlignment(Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignHCenter)
            p_lbl.setCursor(Qt.CursorShape.PointingHandCursor)
            p_lbl.mousePressEvent = lambda e: self.toggle_format()
            time_row.addWidget(p_lbl)

            col.addWidget(c_lbl)
            col.addLayout(time_row)
            self.cities_layout.addWidget(col_widget)
            self.time_labels.append((t_lbl, p_lbl))

        self.update_clocks()
        if hasattr(self, "timer"):
            self.timer.start(1000)

    def showEvent(self, event):
        super().showEvent(event)
        self.update_clocks()

    def update_clocks(self):
        if not self.isVisible() or (self.window() and not self.window().isVisible()):
            return
        now_utc = datetime.datetime.now(datetime.timezone.utc)
        is_24 = self.config.get("clock_24h", True)
        cities = self.config.get("worldclock_cities", DEFAULT_WORLDCLOCK_CITIES)[:4]
        if len(self.time_labels) != len(cities):
            self.rebuild_cities()
            return
        for idx, city in enumerate(cities):
            if idx < len(self.time_labels):
                offset_val = float(city.get("offset", 0))
                c_time = now_utc + datetime.timedelta(hours=offset_val)
                t_str = c_time.strftime("%H:%M" if is_24 else "%I:%M")
                p_str = "" if is_24 else c_time.strftime("%p").lower()
                t_lbl, p_lbl = self.time_labels[idx]
                t_lbl.setText(t_str)
                p_lbl.setText(p_str)
                p_lbl.setVisible(not is_24)

    def open_settings(self):
        dialog = WorldClockConfigDialog(self, self.config, self.on_settings_saved)
        dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        dialog.exec()

    def on_settings_saved(self):
        if self.save_cb:
            self.save_cb()
        self.rebuild_cities()
        if hasattr(self, "tab") and self.tab and hasattr(self.tab, "refresh_all_clocks"):
            self.tab.refresh_all_clocks()

    def get_context_menu_actions(self, menu):
        is_24 = self.config.get("clock_24h", True)
        lbl = "switch to 12h format" if is_24 else "switch to 24h format"
        act_fmt = menu.addAction(lbl)
        act_fmt.triggered.connect(self.toggle_format)
        act_cfg = menu.addAction("configure cities...")
        act_cfg.triggered.connect(self.open_settings)
        return [act_fmt, act_cfg]

    def cleanup(self):
        if hasattr(self, "timer") and self.timer.isActive():
            self.timer.stop()

class DashboardWidgetCard(QFrame):
    def __init__(self, widget_id, meta, inner_widget, tab, is_edit_mode=False):
        super().__init__(tab.canvas)
        self.widget_id = widget_id
        self.meta = meta
        self.inner_widget = inner_widget
        self.tab = tab
        if hasattr(self.inner_widget, "tab"):
            self.inner_widget.tab = tab
        else:
            setattr(self.inner_widget, "tab", tab)
        self.is_edit_mode = is_edit_mode
        self.dragging = False
        self.drag_start = QPoint()
        self.setObjectName("WidgetCard")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        w, h = get_widget_dimensions(meta.get("size", "4x2"))
        self.setFixedSize(w, h)

        self.card_layout = QVBoxLayout(self)
        self.card_layout.setContentsMargins(0, 0, 0, 0)
        self.card_layout.setSpacing(0)

        self.edit_bar = QWidget()
        self.edit_bar.setObjectName("CardEditBar")
        self.edit_bar.setFixedHeight(22)
        edit_layout = QHBoxLayout(self.edit_bar)
        edit_layout.setContentsMargins(8, 2, 8, 2)
        edit_layout.setSpacing(4)

        title = QLabel(meta.get("title", widget_id).lower())
        title.setObjectName("CardTitle")
        edit_layout.addWidget(title)
        edit_layout.addStretch()

        if hasattr(self.inner_widget, "open_settings") or hasattr(self.inner_widget, "toggle_format"):
            self.btn_settings = QPushButton("⚙")
            self.btn_settings.setObjectName("CardSettingsBtn")
            self.btn_settings.setCursor(Qt.CursorShape.PointingHandCursor)
            if hasattr(self.inner_widget, "open_settings"):
                self.btn_settings.clicked.connect(self.inner_widget.open_settings)
            elif hasattr(self.inner_widget, "toggle_format"):
                self.btn_settings.clicked.connect(self.inner_widget.toggle_format)
            edit_layout.addWidget(self.btn_settings)

        self.btn_del = QPushButton("x")
        self.btn_del.setObjectName("CardDelBtn")
        self.btn_del.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_del.clicked.connect(lambda: self.tab.remove_widget(self.widget_id))
        edit_layout.addWidget(self.btn_del)

        self.card_layout.addWidget(self.edit_bar)
        self.card_layout.addWidget(self.inner_widget)
        self.set_edit_mode(is_edit_mode)


    def set_edit_mode(self, enabled):
        self.is_edit_mode = enabled
        self.edit_bar.setVisible(enabled)
        self.setProperty("inEdit", enabled)
        self.style().unpolish(self)
        self.style().polish(self)
        self.setCursor(Qt.CursorShape.OpenHandCursor if enabled else Qt.CursorShape.ArrowCursor)
        if hasattr(self, "inner_widget") and self.inner_widget:
            self.inner_widget.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, enabled)
        self.update()

    def contextMenuEvent(self, event):
        menu = QMenu()

        has_actions = False
        if hasattr(self.inner_widget, "get_context_menu_actions"):
            actions = self.inner_widget.get_context_menu_actions(menu)
            has_actions = bool(actions)
        if has_actions:
            menu.addSeparator()

        del_action = menu.addAction("remove widget")
        del_action.triggered.connect(lambda: self.tab.remove_widget(self.widget_id))

        menu.exec(event.globalPos())
        win = self.window()
        if win and hasattr(win, "release_keyboard_focus"):
            win.release_keyboard_focus()
        event.accept()

    def mousePressEvent(self, event):
        if self.is_edit_mode and event.button() == Qt.MouseButton.LeftButton:
            self.dragging = True
            self.drag_start = event.pos()
            self.setCursor(Qt.CursorShape.ClosedHandCursor)
            self.raise_()
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self.dragging:
            delta = event.pos() - self.drag_start
            new_pos = self.pos() + delta
            new_x = max(10, new_pos.x())
            max_y = max(10, self.tab.canvas.height() - self.height() - 10)
            new_y = max(10, min(new_pos.y(), max_y))
            self.move(new_x, new_y)
            self.tab.on_card_dragged(self.widget_id, new_x, new_y)
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if self.dragging and event.button() == Qt.MouseButton.LeftButton:
            self.dragging = False
            self.setCursor(Qt.CursorShape.OpenHandCursor if self.is_edit_mode else Qt.CursorShape.ArrowCursor)
            sc, sr = get_widget_grid_span(self.meta.get("size", "2x2"))
            target_col = max(0, round((self.x() - START_X) / COL_STEP))
            target_row = max(0, min(MAX_ROWS - sr, round((self.y() - START_Y) / ROW_STEP)))
            occupied = self.tab.get_occupied_grid(exclude_id=self.widget_id)
            final_col, final_row = find_nearest_free_slot(occupied, target_col, target_row, sc, sr, exclude_id=self.widget_id)
            final_x = START_X + final_col * COL_STEP
            final_y = START_Y + final_row * ROW_STEP
            self.move(final_x, final_y)
            self.tab.save_card_position(self.widget_id, final_x, final_y)
            event.accept()
            return
        super().mouseReleaseEvent(event)

    def cleanup(self):
        if hasattr(self.inner_widget, "cleanup"):
            self.inner_widget.cleanup()

class QuickLaunchConfigDialog(QDialog):
    def __init__(self, parent_widget, config, on_save_cb):
        super().__init__(parent_widget.window() if parent_widget else None)
        self.parent_widget = parent_widget
        self.config = config
        self.on_save_cb = on_save_cb
        self.setObjectName("QuickLaunchModal")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setFixedSize(440, 360)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        self.root = QFrame(self)
        self.root.setObjectName("MainContainer")
        main_layout.addWidget(self.root)

        root_layout = QVBoxLayout(self.root)
        root_layout.setContentsMargins(18, 16, 18, 16)
        root_layout.setSpacing(10)

        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(0, 0, 0, 0)
        title = QLabel("quick launch shortcuts")
        title.setObjectName("CatalogHeaderTitle")
        header_layout.addWidget(title)
        header_layout.addStretch()

        close_btn = QPushButton("x")
        close_btn.setObjectName("CatalogCloseBtn")
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.clicked.connect(self.close)
        header_layout.addWidget(close_btn)
        root_layout.addLayout(header_layout)

        apps = list(self.config.get("quicklaunch_apps", DEFAULT_QUICKLAUNCH_APPS))
        while len(apps) < 4:
            apps.append({"title": f"app {len(apps)+1}", "app": "Terminal"})

        self.inputs = []
        for i in range(4):
            item_data = apps[i]
            row_frame = QFrame()
            row_frame.setObjectName("CatalogCard")
            row_layout = QHBoxLayout(row_frame)
            row_layout.setContentsMargins(10, 6, 10, 6)
            row_layout.setSpacing(8)

            num_lbl = QLabel(f"#{i+1}")
            num_lbl.setObjectName("CalDayHeader")
            num_lbl.setFixedWidth(18)
            row_layout.addWidget(num_lbl)

            t_edit = QLineEdit(str(item_data.get("title", "")))
            t_edit.setObjectName("CatalogSearchInput")
            t_edit.setPlaceholderText("title")
            t_edit.setFixedWidth(90)
            row_layout.addWidget(t_edit)

            a_edit = QLineEdit(str(item_data.get("app", "")))
            a_edit.setObjectName("CatalogSearchInput")
            a_edit.setPlaceholderText("app name or path")
            row_layout.addWidget(a_edit)

            browse_btn = QPushButton("browse")
            browse_btn.setObjectName("WeatherCityBtn")
            browse_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            browse_btn.clicked.connect(lambda ch, ed=a_edit, ted=t_edit: self.browse_app(ed, ted))
            row_layout.addWidget(browse_btn)

            self.inputs.append((t_edit, a_edit))
            root_layout.addWidget(row_frame)

        root_layout.addStretch()

        btn_row = QHBoxLayout()
        btn_row.setSpacing(10)
        btn_row.addStretch()

        cancel_btn = QPushButton("cancel")
        cancel_btn.setObjectName("TopHeaderBtn")
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.clicked.connect(self.close)
        btn_row.addWidget(cancel_btn)

        save_btn = QPushButton("save")
        save_btn.setObjectName("CatalogSaveBtn")
        save_btn.setFixedSize(80, 26)
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.clicked.connect(self.save)
        btn_row.addWidget(save_btn)

        root_layout.addLayout(btn_row)

        try:
            import AppKit
            defaults = AppKit.NSUserDefaults.standardUserDefaults()
            is_dark = defaults.stringForKey_("AppleInterfaceStyle") == "Dark" if defaults else True
        except Exception:
            is_dark = True
        self.setStyleSheet(get_catalog_theme(is_dark))

    def browse_app(self, app_edit, title_edit):
        path, _ = QFileDialog.getOpenFileName(self, "Select Application", "/Applications", "Applications (*.app)")
        if path:
            app_edit.setText(path)
            app_name = os.path.basename(path).replace(".app", "").lower()
            if not title_edit.text().strip():
                title_edit.setText(app_name[:10])

    def save(self):
        new_apps = []
        for t_edit, a_edit in self.inputs:
            t = t_edit.text().strip() or "app"
            a = a_edit.text().strip() or "Terminal"
            new_apps.append({"title": t, "app": a})
        self.config["quicklaunch_apps"] = new_apps
        if self.on_save_cb:
            self.on_save_cb()
        self.close()

    def showEvent(self, event):
        super().showEvent(event)
        self._center()
        try:
            from main import apply_liquid_glass
            apply_liquid_glass(self, radius=20.0)
            view_ptr = int(self.winId())
            import objc
            from AppKit import NSStatusWindowLevel
            ns_view = objc.objc_object(c_void_p=view_ptr)
            window = ns_view.window()
            if window:
                window.setLevel_(NSStatusWindowLevel + 2)
                window.makeKeyAndOrderFront_(None)
        except Exception:
            pass

    def _center(self):
        parent_win = self.parentWidget()
        if parent_win and parent_win.isVisible():
            geo = parent_win.geometry()
            self.move(geo.x() + (geo.width() - self.width()) // 2, geo.y() + (geo.height() - self.height()) // 2)
        else:
            primary = QApplication.primaryScreen()
            if primary:
                sgeo = primary.availableGeometry()
                self.move(sgeo.x() + (sgeo.width() - self.width()) // 2, sgeo.y() + (sgeo.height() - self.height()) // 2)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        super().keyPressEvent(event)

    def closeEvent(self, event):
        win = self.parent_widget.window() if self.parent_widget else None
        if win and hasattr(win, "release_keyboard_focus"):
            win.release_keyboard_focus(force=True)
        super().closeEvent(event)

class WorldClockConfigDialog(QDialog):
    def __init__(self, parent_widget, config, on_save_cb):
        super().__init__(None)
        self.parent_widget = parent_widget
        self.config = config
        self.on_save_cb = on_save_cb
        self.is_24 = self.config.get("clock_24h", True)
        self.setObjectName("WorldClockModal")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setFixedSize(460, 410)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        self.root = QFrame(self)
        self.root.setObjectName("MainContainer")
        main_layout.addWidget(self.root)

        root_layout = QVBoxLayout(self.root)
        root_layout.setContentsMargins(18, 16, 18, 16)
        root_layout.setSpacing(10)

        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(0, 0, 0, 0)
        title = QLabel("world clock cities")
        title.setObjectName("CatalogHeaderTitle")
        header_layout.addWidget(title)
        header_layout.addStretch()

        self.fmt_btn = QPushButton("format: 24h" if self.is_24 else "format: 12h")
        self.fmt_btn.setObjectName("TopHeaderBtn")
        self.fmt_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.fmt_btn.clicked.connect(self.toggle_dialog_format)
        header_layout.addWidget(self.fmt_btn)

        close_btn = QPushButton("x")
        close_btn.setObjectName("CatalogCloseBtn")
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.clicked.connect(self.close)
        header_layout.addWidget(close_btn)
        root_layout.addLayout(header_layout)

        preset_row = QHBoxLayout()
        preset_row.setSpacing(6)
        preset_lbl = QLabel("presets:")
        preset_lbl.setObjectName("CalDayHeader")
        preset_row.addWidget(preset_lbl)
        self.preset_buttons = []
        presets = [("lon", 0), ("par", 1), ("nyc", -5), ("tyo", 9), ("dxb", 4)]
        for pname, poff in presets:
            p_btn = QPushButton(f"{pname} ({poff:+d})")
            p_btn.setObjectName("WeatherCityBtn")
            p_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            p_btn.clicked.connect(lambda ch, n=pname, o=poff: self.add_city(n, o))
            preset_row.addWidget(p_btn)
            self.preset_buttons.append(p_btn)
        preset_row.addStretch()
        root_layout.addLayout(preset_row)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setStyleSheet("background: transparent;")

        self.city_container = QWidget()
        self.city_layout = QVBoxLayout(self.city_container)
        self.city_layout.setContentsMargins(0, 0, 0, 0)
        self.city_layout.setSpacing(6)
        scroll.setWidget(self.city_container)
        root_layout.addWidget(scroll)

        self.rows = []
        cities = list(self.config.get("worldclock_cities", DEFAULT_WORLDCLOCK_CITIES))[:4]
        if not cities:
            cities = list(DEFAULT_WORLDCLOCK_CITIES)[:4]
        for c in cities:
            self.add_city_row(c.get("name", "city"), c.get("offset", 0))

        add_btn_row = QHBoxLayout()
        self.add_btn = QPushButton("+ add city")
        self.add_btn.setObjectName("TopHeaderBtn")
        self.add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_btn.clicked.connect(lambda: self.add_city("city", 0))
        add_btn_row.addWidget(self.add_btn)
        add_btn_row.addStretch()
        root_layout.addLayout(add_btn_row)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(10)
        btn_row.addStretch()

        cancel_btn = QPushButton("cancel")
        cancel_btn.setObjectName("TopHeaderBtn")
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.clicked.connect(self.close)
        btn_row.addWidget(cancel_btn)

        save_btn = QPushButton("save")
        save_btn.setObjectName("CatalogSaveBtn")
        save_btn.setFixedSize(80, 26)
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.clicked.connect(self.save)
        btn_row.addWidget(save_btn)

        root_layout.addLayout(btn_row)

        self._update_add_btn_state()

        try:
            import AppKit
            defaults = AppKit.NSUserDefaults.standardUserDefaults()
            is_dark = defaults.stringForKey_("AppleInterfaceStyle") == "Dark" if defaults else True
        except Exception:
            is_dark = True
        self.setStyleSheet(get_catalog_theme(is_dark))

    def _update_add_btn_state(self):
        can_add = len(self.rows) < 4
        self.add_btn.setEnabled(can_add)
        for p_btn in getattr(self, "preset_buttons", []):
            p_btn.setEnabled(can_add)

    def toggle_dialog_format(self):
        self.is_24 = not self.is_24
        self.fmt_btn.setText("format: 24h" if self.is_24 else "format: 12h")

    def add_city(self, name, offset):
        if len(self.rows) >= 4:
            return
        self.add_city_row(name, offset)
        self._update_add_btn_state()

    def add_city_row(self, name, offset):
        row_frame = QFrame()
        row_frame.setObjectName("CatalogCard")
        r_layout = QHBoxLayout(row_frame)
        r_layout.setContentsMargins(10, 6, 10, 6)
        r_layout.setSpacing(8)

        n_edit = QLineEdit(str(name))
        n_edit.setObjectName("CatalogSearchInput")
        n_edit.setPlaceholderText("city name")
        n_edit.setFixedWidth(130)
        r_layout.addWidget(n_edit)

        off_lbl = QLabel("UTC offset:")
        off_lbl.setObjectName("CalDayHeader")
        r_layout.addWidget(off_lbl)

        off_edit = QLineEdit(str(offset))
        off_edit.setObjectName("CatalogSearchInput")
        off_edit.setPlaceholderText("e.g. 0 or -5")
        off_edit.setFixedWidth(75)
        r_layout.addWidget(off_edit)

        r_layout.addStretch()

        del_btn = QPushButton("×")
        del_btn.setObjectName("CardDelBtn")
        del_btn.setFixedSize(20, 20)
        del_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        row_data = {"frame": row_frame, "name_edit": n_edit, "offset_edit": off_edit}
        del_btn.clicked.connect(lambda: self.remove_city_row(row_data))
        r_layout.addWidget(del_btn)

        self.rows.append(row_data)
        self.city_layout.addWidget(row_frame)

    def remove_city_row(self, row_data):
        if len(self.rows) <= 1:
            return
        if row_data in self.rows:
            self.rows.remove(row_data)
            row_data["frame"].deleteLater()
            self._update_add_btn_state()

    def save(self):
        new_cities = []
        for r in self.rows:
            name = r["name_edit"].text().strip().lower() or "city"
            raw_off = r["offset_edit"].text().strip().replace("+", "")
            try:
                if ":" in raw_off:
                    parts = raw_off.split(":")
                    sign = -1 if raw_off.startswith("-") else 1
                    h = abs(float(parts[0]))
                    m = float(parts[1]) if len(parts) > 1 else 0.0
                    offset = sign * (h + m / 60.0)
                else:
                    offset = float(raw_off)
                if offset.is_integer():
                    offset = int(offset)
            except Exception:
                offset = 0
            new_cities.append({"name": name, "offset": offset})
        if not new_cities:
            new_cities = list(DEFAULT_WORLDCLOCK_CITIES)[:4]
        self.config["clock_24h"] = self.is_24
        self.config["worldclock_cities"] = new_cities[:4]
        if self.on_save_cb:
            self.on_save_cb()
        self.close()

    def showEvent(self, event):
        super().showEvent(event)
        self._center()
        self.activateWindow()
        self.raise_()
        try:
            from main import apply_liquid_glass
            apply_liquid_glass(self, radius=20.0)
            view_ptr = int(self.winId())
            import objc
            from AppKit import NSStatusWindowLevel
            ns_view = objc.objc_object(c_void_p=view_ptr)
            window = ns_view.window()
            if window:
                window.setLevel_(NSStatusWindowLevel + 2)
                window.makeKeyAndOrderFront_(None)
        except Exception:
            pass

    def _center(self):
        parent_win = self.parentWidget()
        if parent_win and parent_win.isVisible():
            geo = parent_win.geometry()
            self.move(geo.x() + (geo.width() - self.width()) // 2, geo.y() + (geo.height() - self.height()) // 2)
        else:
            primary = QApplication.primaryScreen()
            if primary:
                sgeo = primary.availableGeometry()
                self.move(sgeo.x() + (sgeo.width() - self.width()) // 2, sgeo.y() + (sgeo.height() - self.height()) // 2)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        super().keyPressEvent(event)

    def closeEvent(self, event):
        win = self.parent_widget.window() if self.parent_widget else None
        if win and hasattr(win, "release_keyboard_focus"):
            win.release_keyboard_focus(force=True)
        super().closeEvent(event)

def get_catalog_theme(is_dark):
    bg_modal = "transparent"
    border_modal = "rgba(255, 255, 255, 30)" if is_dark else "rgba(0, 0, 0, 25)"
    card_bg = "rgba(128, 128, 128, 40)"
    card_hover = "rgba(128, 128, 128, 65)"
    card_border = "none"
    text = "#ffffff" if is_dark else "#000000"
    sub_text = "rgba(255, 255, 255, 140)" if is_dark else "rgba(0, 0, 0, 140)"
    badge_bg = "rgba(128, 128, 128, 30)"
    btn_bg = "rgba(128, 128, 128, 40)"
    btn_hover = "rgba(128, 128, 128, 70)"
    scroll_handle = "rgba(255, 255, 255, 45)" if is_dark else "rgba(0, 0, 0, 45)"
    scroll_hover = "rgba(255, 255, 255, 75)" if is_dark else "rgba(0, 0, 0, 75)"
    search_bg = "rgba(128, 128, 128, 40)"

    return f"""
    QDialog {{
        background: transparent;
    }}
    QFrame#MainContainer {{
        background: {bg_modal};
        border-radius: 20px;
        border: 1px solid {border_modal};
    }}
    QLabel#CatalogHeaderTitle {{
        color: {text};
        font-family: 'Menlo';
        font-size: 15px;
        font-weight: bold;
    }}
    QPushButton#CatalogCloseBtn {{
        color: {sub_text};
        background: transparent;
        border: none;
        font-family: 'Menlo';
        font-size: 14px;
        padding: 4px 8px;
        border-radius: 6px;
    }}
    QPushButton#CatalogCloseBtn:hover {{
        color: {text};
        background: {btn_hover};
    }}
    QLineEdit#CatalogSearchInput, QDoubleSpinBox#CatalogSearchInput {{
        background: {search_bg};
        border-radius: 8px;
        padding: 5px 10px;
        color: {text};
        font-family: 'Menlo';
        font-size: 11px;
        border: 1px solid transparent;
    }}
    QLineEdit#CatalogSearchInput:focus, QDoubleSpinBox#CatalogSearchInput:focus {{
        border: 1px solid {border_modal};
    }}
    QDoubleSpinBox#CatalogSearchInput::up-button, QDoubleSpinBox#CatalogSearchInput::down-button {{
        width: 14px;
        background: transparent;
        border: none;
    }}
    QFrame#CatalogCard {{
        background: {card_bg};
        border: none;
        border-radius: 12px;
    }}
    QFrame#CatalogCard:hover {{
        background: {card_hover};
    }}
    QLabel#CatalogCardTitle {{
        color: {text};
        font-family: 'Menlo';
        font-size: 13px;
        font-weight: bold;
    }}
    QLabel#CatalogBadge {{
        color: {sub_text};
        background: {badge_bg};
        border: none;
        border-radius: 4px;
        padding: 2px 6px;
        font-family: 'Menlo';
        font-size: 10px;
    }}
    QPushButton#CatalogAddBtn {{
        color: {text};
        background: {btn_bg};
        border: none;
        border-radius: 6px;
        padding: 5px 12px;
        font-family: 'Menlo';
        font-size: 12px;
    }}
    QPushButton#CatalogAddBtn:hover {{
        background: {btn_hover};
    }}
    QLabel#CatalogActiveBadge {{
        color: {sub_text};
        font-family: 'Menlo';
        font-size: 12px;
        padding: 5px 8px;
    }}
    QLabel#CalDayHeader {{
        color: {sub_text};
        font-family: 'Menlo';
        font-size: 10px;
        font-weight: bold;
    }}
    QPushButton#WeatherCityBtn {{
        color: {text};
        background: {btn_bg};
        border-radius: 5px;
        padding: 4px 8px;
        font-family: 'Menlo';
        font-size: 10px;
        border: none;
    }}
    QPushButton#WeatherCityBtn:hover {{
        background: {btn_hover};
    }}
    QPushButton#TopHeaderBtn {{
        color: {text};
        background: {btn_bg};
        border-radius: 6px;
        padding: 4px 10px;
        font-family: 'Menlo';
        font-size: 11px;
        border: none;
    }}
    QPushButton#TopHeaderBtn:hover {{
        background: {btn_hover};
    }}
    QPushButton#CatalogSaveBtn {{
        color: {text};
        background: {btn_bg};
        border-radius: 6px;
        font-family: 'Menlo';
        font-size: 11px;
        font-weight: bold;
        border: none;
    }}
    QPushButton#CatalogSaveBtn:hover {{
        background: {btn_hover};
    }}
    QPushButton#CardDelBtn {{
        color: #ff453a;
        background: rgba(255, 69, 58, 40);
        border-radius: 4px;
        font-family: 'Menlo';
        font-size: 13px;
        font-weight: bold;
        border: none;
    }}
    QPushButton#CardDelBtn:hover {{
        background: rgba(255, 69, 58, 80);
    }}
    QScrollBar:vertical {{
        border: none;
        background: transparent;
        width: 6px;
        margin: 0px 2px 0px 2px;
    }}
    QScrollBar::handle:vertical {{
        background: {scroll_handle};
        border-radius: 3px;
        min-height: 30px;
    }}
    QScrollBar::handle:vertical:hover {{
        background: {scroll_hover};
    }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0px;
        background: none;
    }}
    QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
        background: none;
    }}
    """

class CatalogDialog(QDialog):
    def __init__(self, tab, parent=None):
        super().__init__(parent)
        self.tab = tab
        self.setObjectName("CatalogModal")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setFixedSize(480, 420)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        self.root = QFrame(self)
        self.root.setObjectName("MainContainer")
        main_layout.addWidget(self.root)

        root_layout = QVBoxLayout(self.root)
        root_layout.setContentsMargins(18, 16, 18, 16)
        root_layout.setSpacing(12)

        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(0, 0, 0, 0)

        title = QLabel("add widgets")
        title.setObjectName("CatalogHeaderTitle")
        header_layout.addWidget(title)
        header_layout.addStretch()

        close_btn = QPushButton("x")
        close_btn.setObjectName("CatalogCloseBtn")
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.clicked.connect(self.close)
        header_layout.addWidget(close_btn)
        root_layout.addLayout(header_layout)

        self.search_input = QLineEdit()
        self.search_input.setObjectName("CatalogSearchInput")
        self.search_input.setPlaceholderText("search widgets...")
        self.search_input.textChanged.connect(self.filter_items)
        root_layout.addWidget(self.search_input)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setStyleSheet("background: transparent;")

        self.container = QWidget()
        self.item_layout = QVBoxLayout(self.container)
        self.item_layout.setContentsMargins(0, 0, 0, 0)
        self.item_layout.setSpacing(8)

        self.rows = []
        self.populate_items()
        self.item_layout.addStretch()
        scroll.setWidget(self.container)
        root_layout.addWidget(scroll)

        try:
            import AppKit
            defaults = AppKit.NSUserDefaults.standardUserDefaults()
            is_dark = defaults.stringForKey_("AppleInterfaceStyle") == "Dark" if defaults else True
        except Exception:
            is_dark = True
        self.setStyleSheet(get_catalog_theme(is_dark))

    def populate_items(self):
        registry = self.tab.plugin.widgets_registry
        active = self.tab.plugin.config.get("active_widgets", [])

        for wid, meta in registry.items():
            row = QFrame()
            row.setObjectName("CatalogCard")
            r_layout = QHBoxLayout(row)
            r_layout.setContentsMargins(12, 10, 12, 10)
            r_layout.setSpacing(10)

            info_layout = QVBoxLayout()
            info_layout.setSpacing(4)
            name_lbl = QLabel(meta.get("title", wid).lower())
            name_lbl.setObjectName("CatalogCardTitle")

            badge_row = QHBoxLayout()
            badge_row.setSpacing(6)
            size_badge = QLabel(meta.get("size", "2x2"))
            size_badge.setObjectName("CatalogBadge")
            badge_row.addWidget(size_badge)

            if meta.get("is_addon"):
                addon_badge = QLabel("addon")
                addon_badge.setObjectName("CatalogBadge")
                badge_row.addWidget(addon_badge)

            badge_row.addStretch()

            info_layout.addWidget(name_lbl)
            info_layout.addLayout(badge_row)

            r_layout.addLayout(info_layout)
            r_layout.addStretch()

            if wid in active:
                badge = QLabel("active")
                badge.setObjectName("CatalogActiveBadge")
                r_layout.addWidget(badge)
            else:
                add_btn = QPushButton("+ add")
                add_btn.setObjectName("CatalogAddBtn")
                add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
                add_btn.clicked.connect(lambda ch, w=wid: self.add_widget(w))
                r_layout.addWidget(add_btn)

            self.item_layout.addWidget(row)
            self.rows.append((meta.get("title", wid).lower(), wid, row))

    def filter_items(self, text):
        query = text.strip().lower()
        for title, wid, row in self.rows:
            match = not query or query in title or query in wid
            row.setVisible(match)

    def add_widget(self, wid):
        self.tab.add_widget(wid)
        self.close()

    def showEvent(self, event):
        super().showEvent(event)
        self._center_on_parent()
        try:
            from main import apply_liquid_glass
            apply_liquid_glass(self, radius=20.0)
            view_ptr = int(self.winId())
            import objc
            ns_view = objc.objc_object(c_void_p=view_ptr)
            window = ns_view.window()
            if window:
                from AppKit import NSStatusWindowLevel
                window.setLevel_(NSStatusWindowLevel + 2)
                window.makeKeyAndOrderFront_(None)
        except Exception:
            pass

    def _center_on_parent(self):
        parent_win = self.tab.window() if self.tab else None
        if parent_win and parent_win.isVisible():
            geo = parent_win.geometry()
            cx = geo.x() + (geo.width() - self.width()) // 2
            cy = geo.y() + (geo.height() - self.height()) // 2
            self.move(cx, cy)
        else:
            primary = QApplication.primaryScreen()
            if primary:
                sgeo = primary.availableGeometry()
                self.move(sgeo.x() + (sgeo.width() - self.width()) // 2, sgeo.y() + (sgeo.height() - self.height()) // 2)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        super().keyPressEvent(event)

    def closeEvent(self, event):
        win = self.tab.window() if self.tab else None
        if win and hasattr(win, "release_keyboard_focus"):
            win.release_keyboard_focus(force=True)
        super().closeEvent(event)

class KDashTab(QWidget):
    def __init__(self, plugin):
        super().__init__()
        self.plugin = plugin
        self.ktools = plugin.ktools
        self.is_edit_mode = False
        self.cards = []
        self.card_map = {}
        self.setObjectName("KDashRoot")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(6, 4, 6, 4)
        main_layout.setSpacing(4)

        header = QHBoxLayout()
        header.setContentsMargins(4, 0, 4, 0)
        header.setSpacing(8)

        header.addStretch()

        self.add_btn = QPushButton("+ add widget")
        self.add_btn.setObjectName("TopHeaderBtn")
        self.add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_btn.setVisible(False)
        self.add_btn.clicked.connect(self.open_catalog)
        header.addWidget(self.add_btn)

        self.edit_btn = QPushButton("edit layout")
        self.edit_btn.setObjectName("TopHeaderBtn")
        self.edit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.edit_btn.clicked.connect(self.toggle_edit_mode)
        header.addWidget(self.edit_btn)

        main_layout.addLayout(header)

        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.scroll = QScrollArea()
        self.scroll.setObjectName("KDashScroll")
        self.scroll.setFixedHeight(374)
        self.scroll.setWidgetResizable(False)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll.wheelEvent = self.scroll_wheel_event
        self.scroll.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.scroll.viewport().setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.scroll.viewport().setAutoFillBackground(False)
        self.scroll.viewport().setStyleSheet("background: transparent;")

        self.canvas = QWidget()
        self.canvas.setObjectName("KDashCanvas")
        self.canvas.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.canvas.mousePressEvent = self.canvas_mouse_press
        self.scroll.setWidget(self.canvas)
        main_layout.addWidget(self.scroll)

        self.update_theme()
        self.rebuild_canvas()

    def canvas_mouse_press(self, event):
        win = self.window()
        if win and hasattr(win, "release_keyboard_focus"):
            win.release_keyboard_focus()
        QWidget.mousePressEvent(self.canvas, event)

    def mousePressEvent(self, event):
        win = self.window()
        if win and hasattr(win, "release_keyboard_focus"):
            win.release_keyboard_focus()
        super().mousePressEvent(event)

    def toggle_clock_format(self):
        is_24 = self.plugin.config.get("clock_24h", True)
        self.plugin.config["clock_24h"] = not is_24
        self.plugin._save_config()
        self.refresh_all_clocks()

    def refresh_all_clocks(self):
        for card in self.cards:
            if hasattr(card.inner_widget, "update_time"):
                card.inner_widget.update_time()
            if hasattr(card.inner_widget, "update_clocks"):
                card.inner_widget.update_clocks()

    def scroll_wheel_event(self, event):
        delta = event.angleDelta()
        if abs(delta.x()) > abs(delta.y()):
            val = self.scroll.horizontalScrollBar().value() - delta.x()
        else:
            val = self.scroll.horizontalScrollBar().value() - delta.y()
        self.scroll.horizontalScrollBar().setValue(val)

    def update_display(self):
        self.update_theme()

    def update_theme(self):
        try:
            import AppKit
            defaults = AppKit.NSUserDefaults.standardUserDefaults()
            is_dark = defaults.stringForKey_("AppleInterfaceStyle") == "Dark" if defaults else True
        except Exception:
            is_dark = True
        theme = get_kdash_theme(is_dark)
        self.setStyleSheet(theme)
        if hasattr(self, "canvas") and self.canvas:
            self.canvas.setStyleSheet(theme)
        for card in self.cards:
            if hasattr(card.inner_widget, "update_theme"):
                try:
                    card.inner_widget.update_theme()
                except Exception:
                    pass

    def get_occupied_grid(self, exclude_id=None):
        occupied = {}
        positions = self.plugin.config.get("positions", {})
        active = self.plugin.config.get("active_widgets", [])
        for wid in active:
            if wid == exclude_id:
                continue
            pos = positions.get(wid)
            if not pos or len(pos) < 2:
                continue
            meta = self.plugin.widgets_registry.get(wid, {})
            sc, sr = get_widget_grid_span(meta.get("size", "2x2"))
            col = max(0, round((pos[0] - START_X) / COL_STEP))
            row = max(0, min(MAX_ROWS - sr, round((pos[1] - START_Y) / ROW_STEP)))
            for dc in range(sc):
                for dr in range(sr):
                    occupied[(col + dc, row + dr)] = wid
        return occupied

    def rebuild_canvas(self):
        for card in self.cards:
            card.cleanup()
            card.deleteLater()
        self.cards.clear()
        self.card_map.clear()

        active = self.plugin.config.get("active_widgets", [])
        positions = self.plugin.config.get("positions", {})
        occupied = {}
        positions_changed = False

        for wid in active:
            meta = self.plugin.widgets_registry.get(wid)
            if not meta:
                continue
            factory = meta.get("factory")
            if not factory:
                continue

            try:
                inner = factory(self.ktools, self.plugin.config, self.plugin._save_config)
            except Exception as e:
                print(f"kdash: error creating {wid}: {e}")
                continue

            card = DashboardWidgetCard(wid, meta, inner, self, self.is_edit_mode)
            sc, sr = get_widget_grid_span(meta.get("size", "2x2"))
            pos = positions.get(wid)
            if pos and len(pos) >= 2:
                target_col = max(0, round((pos[0] - START_X) / COL_STEP))
                target_row = max(0, min(MAX_ROWS - sr, round((pos[1] - START_Y) / ROW_STEP)))
            else:
                target_col, target_row = 0, 0

            col, row = find_nearest_free_slot(occupied, target_col, target_row, sc, sr, exclude_id=wid)
            final_x = START_X + col * COL_STEP
            final_y = START_Y + row * ROW_STEP

            for dc in range(sc):
                for dr in range(sr):
                    occupied[(col + dc, row + dr)] = wid

            if not pos or pos[0] != final_x or pos[1] != final_y:
                positions[wid] = [final_x, final_y]
                positions_changed = True

            card.move(final_x, final_y)
            card.show()
            self.cards.append(card)
            self.card_map[wid] = card

        if positions_changed:
            self.plugin.config["positions"] = positions
            self.plugin._save_config()

        self.update_canvas_size()

    def update_canvas_size(self):
        max_x = max((c.x() + c.width() for c in self.cards), default=746)
        total_w = max(max_x + 30, 746)
        self.canvas.setFixedSize(total_w, 370)

    def on_card_dragged(self, wid, x, y):
        card = self.card_map.get(wid)
        if card:
            needed_w = x + card.width() + 40
            if needed_w > self.canvas.width():
                self.canvas.setFixedWidth(needed_w)

    def save_card_position(self, wid, x, y):
        positions = self.plugin.config.setdefault("positions", {})
        positions[wid] = [x, y]
        self.plugin._save_config()
        self.update_canvas_size()

    def toggle_edit_mode(self):
        self.is_edit_mode = not self.is_edit_mode
        self.edit_btn.setText("done" if self.is_edit_mode else "edit layout")
        self.edit_btn.setProperty("active", self.is_edit_mode)
        self.edit_btn.style().unpolish(self.edit_btn)
        self.edit_btn.style().polish(self.edit_btn)
        self.add_btn.setVisible(self.is_edit_mode)

        for card in self.cards:
            card.set_edit_mode(self.is_edit_mode)

    def remove_widget(self, wid):
        active = self.plugin.config.get("active_widgets", [])
        if wid in active:
            active.remove(wid)
            positions = self.plugin.config.get("positions", {})
            if wid in positions:
                del positions[wid]
                self.plugin.config["positions"] = positions
            self.plugin._save_config()
            self.rebuild_canvas()

    def add_widget(self, wid):
        active = self.plugin.config.get("active_widgets", [])
        if wid not in active:
            active.append(wid)
            meta = self.plugin.widgets_registry.get(wid, {})
            sc, sr = get_widget_grid_span(meta.get("size", "2x2"))
            occupied = self.get_occupied_grid()
            col, row = find_nearest_free_slot(occupied, 0, 0, sc, sr)
            final_x = START_X + col * COL_STEP
            final_y = START_Y + row * ROW_STEP
            positions = self.plugin.config.setdefault("positions", {})
            positions[wid] = [final_x, final_y]
            self.plugin._save_config()
            self.rebuild_canvas()

    def open_catalog(self):
        dialog = CatalogDialog(self, self)
        dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        dialog.exec()

    def cleanup(self):
        for card in self.cards:
            card.cleanup()

class Plugin:
    def __init__(self, ktools):
        self.ktools = ktools
        self.name = "kshelladdon_kdash"
        self.plugin_dir = os.path.dirname(os.path.abspath(__file__))
        self.config_path = os.path.join(self.plugin_dir, "kdash.json")
        self.config = {}
        self.widget = None
        self.widgets_registry = {}

        self._load_config()
        self._register_builtins()

        QTimer.singleShot(250, self.register_with_kshell)
        QTimer.singleShot(600, self.discover_external_addons)

    def get_actions(self):
        return []

    def update_theme(self):
        if self.widget and hasattr(self.widget, "update_display"):
            self.widget.update_display()

    def _load_config(self):
        default_config = {
            "active_widgets": [
                "clock",
                "weather",
                "sysinfo",
                "battery",
                "quicklaunch",
                "calendar",
                "sysinfo_full",
                "calculator",
                "nowplaying",
                "todo",
                "worldclock",
                "timer",
                "storage"
            ],
            "positions": {
                "clock": [20, 15],
                "weather": [20, 130],
                "quicklaunch": [20, 245],
                "sysinfo": [250, 15],
                "battery": [365, 15],
                "calendar": [480, 15],
                "sysinfo_full": [480, 245],
                "calculator": [710, 15],
                "nowplaying": [710, 245],
                "todo": [940, 15],
                "worldclock": [940, 245],
                "timer": [1170, 15],
                "storage": [1170, 130]
            },
            "clock_24h": True,
            "quicklaunch_apps": DEFAULT_QUICKLAUNCH_APPS,
            "worldclock_cities": DEFAULT_WORLDCLOCK_CITIES,
            "weather_city": "",
            "todo_items": [
                {"text": "Review code", "done": False},
                {"text": "Check dashboard", "done": True}
            ]
        }
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    self.config = json.load(f)
                dirty = False
                if "positions" not in self.config:
                    self.config["positions"] = default_config["positions"]
                    dirty = True
                if "clock_24h" not in self.config:
                    self.config["clock_24h"] = True
                    dirty = True
                if "quicklaunch_apps" not in self.config:
                    self.config["quicklaunch_apps"] = DEFAULT_QUICKLAUNCH_APPS
                    dirty = True
                if "worldclock_cities" not in self.config:
                    self.config["worldclock_cities"] = DEFAULT_WORLDCLOCK_CITIES
                    dirty = True
                if dirty:
                    self._save_config()
            except Exception:
                self.config = default_config
        else:
            self.config = default_config
            self._save_config()

    def _save_config(self):
        try:
            with open(self.config_path, "w", encoding="utf-8") as f:
                json.dump(self.config, f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"kdash: failed to save config {e}")

    def _register_builtins(self):
        self.register_widget("clock", {
            "title": "clock",
            "size": "4x2",
            "factory": lambda kt, cfg, cb: ClockWidget4x2(kt, cfg, cb)
        })
        self.register_widget("clock_mini", {
            "title": "mini clock",
            "size": "2x2",
            "factory": lambda kt, cfg, cb: ClockWidget2x2(kt, cfg, cb)
        })
        self.register_widget("weather", {
            "title": "weather",
            "size": "4x2",
            "factory": lambda kt, cfg, cb: WeatherWidget4x2(kt, cfg, cb)
        })
        self.register_widget("sysinfo", {
            "title": "sysinfo",
            "size": "2x2",
            "factory": lambda kt, cfg, cb: SysInfoWidget2x2(kt, cfg, cb)
        })
        self.register_widget("sysinfo_full", {
            "title": "sysinfo monitor",
            "size": "4x2",
            "factory": lambda kt, cfg, cb: SysInfoFullWidget4x2(kt, cfg, cb)
        })
        self.register_widget("battery", {
            "title": "battery",
            "size": "2x2",
            "factory": lambda kt, cfg, cb: BatteryWidget2x2(kt, cfg, cb)
        })
        self.register_widget("storage", {
            "title": "storage",
            "size": "2x2",
            "factory": lambda kt, cfg, cb: StorageWidget2x2(kt, cfg, cb)
        })
        self.register_widget("quicklaunch", {
            "title": "quick launch",
            "size": "4x2",
            "factory": lambda kt, cfg, cb: QuickLaunchWidget4x2(kt, cfg, cb)
        })
        self.register_widget("calendar", {
            "title": "calendar",
            "size": "4x4",
            "factory": lambda kt, cfg, cb: CalendarWidget4x4(kt, cfg, cb)
        })
        self.register_widget("timer", {
            "title": "timer",
            "size": "2x2",
            "factory": lambda kt, cfg, cb: TimerWidget2x2(kt, cfg, cb)
        })
        self.register_widget("calculator", {
            "title": "calculator",
            "size": "4x4",
            "factory": lambda kt, cfg, cb: CalculatorWidget4x4(kt, cfg, cb)
        })
        self.register_widget("nowplaying", {
            "title": "now playing",
            "size": "4x2",
            "factory": lambda kt, cfg, cb: NowPlayingWidget4x2(kt, cfg, cb)
        })
        self.register_widget("todo", {
            "title": "todo",
            "size": "4x4",
            "factory": lambda kt, cfg, cb: TodoWidget4x4(kt, cfg, cb)
        })
        self.register_widget("worldclock", {
            "title": "world clock",
            "size": "4x2",
            "factory": lambda kt, cfg, cb: WorldClockWidget4x2(kt, cfg, cb)
        })

    def register_widget(self, widget_id, widget_info):
        self.widgets_registry[widget_id] = widget_info
        if self.widget and not isdeleted(self.widget) and hasattr(self.widget, "rebuild_canvas"):
            active = self.config.get("active_widgets", [])
            if widget_id in active:
                self.widget.rebuild_canvas()

    def unregister_widget(self, widget_id, remove_from_config=False):
        if widget_id in self.widgets_registry:
            del self.widgets_registry[widget_id]
        if self.widget and not isdeleted(self.widget):
            if remove_from_config and hasattr(self.widget, "remove_widget"):
                self.widget.remove_widget(widget_id)
            elif hasattr(self.widget, "rebuild_canvas"):
                self.widget.rebuild_canvas()

    def discover_external_addons(self):
        if not hasattr(self.ktools, "plugins"):
            return
        rebuild_needed = False
        active = self.config.get("active_widgets", [])
        for name, plugin in self.ktools.plugins.items():
            if name.startswith(("kdashaddon_", "kdashboardaddon_")) and hasattr(plugin, "get_kdash_widgets"):
                try:
                    widgets = plugin.get_kdash_widgets()
                    if isinstance(widgets, dict):
                        for wid, meta in widgets.items():
                            item_meta = dict(meta)
                            item_meta.setdefault("is_addon", True)
                            self.widgets_registry[wid] = item_meta
                            if wid in active:
                                rebuild_needed = True
                except Exception as e:
                    print(f"kdash: error discovering widgets from {name}: {e}")
        if rebuild_needed and self.widget and not isdeleted(self.widget) and hasattr(self.widget, "rebuild_canvas"):
            self.widget.rebuild_canvas()

    def register_with_kshell(self):
        try:
            kshell_plugin = self.ktools.plugins.get("kshell")
            if kshell_plugin and hasattr(kshell_plugin, "shell") and kshell_plugin.shell:
                if not self.widget:
                    try:
                        from main import apply_liquid_glass
                        apply_liquid_glass(kshell_plugin.shell, radius=24.0)
                    except Exception:
                        pass
                    self.widget = KDashTab(self)
                    kshell_plugin.shell.register_tab("kdash", "dashboard", self.widget)
            else:
                QTimer.singleShot(250, self.register_with_kshell)
        except Exception:
            pass

    def unload(self):
        if self.widget:
            try:
                self.widget.cleanup()
            except Exception:
                pass

            kshell_plugin = self.ktools.plugins.get("kshell")
            if kshell_plugin and hasattr(kshell_plugin, "shell") and kshell_plugin.shell:
                kshell_plugin.shell.unregister_tab("kdash")

            try:
                self.widget.deleteLater()
            except Exception:
                pass
            self.widget = None
