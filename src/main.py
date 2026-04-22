import sys
import threading
from PySide6.QtWidgets import QApplication, QSystemTrayIcon, QMenu
from PySide6.QtGui import QIcon, QAction
from ui.settings_window import SettingsWindow
from core.hotkey_service import HotkeyService

import json
import os

def get_resource_path(relative_path):
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class SmartClipApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.app.setQuitOnLastWindowClosed(False)
        
        # Load theme
        try:
            theme_path = get_resource_path(os.path.join("src", "ui", "styles", "theme.qss"))
            with open(theme_path, "r", encoding="utf-8") as f:
                self.app.setStyleSheet(f.read())
        except FileNotFoundError:
            pass
            
        # Initialize Core Services
        self.hotkey_service = HotkeyService()
        self.hotkey_service.notification_signal.connect(self.show_notification)
        
        self.settings_window = SettingsWindow(hotkey_service=self.hotkey_service)
        self.setup_tray()
        
    def setup_tray(self):
        self.tray_icon = QSystemTrayIcon(self.app)
        
        # Use a standard system icon as a temporary placeholder so the tray can be visible
        from PySide6.QtWidgets import QStyle
        icon = self.app.style().standardIcon(QStyle.StandardPixmap.SP_ComputerIcon)
        self.tray_icon.setIcon(icon)
        
        self.tray_icon.setToolTip("SmartClip - 智能剪贴板提取")
        
        # Context Menu
        menu = QMenu()
        
        settings_action = QAction("设置 (Settings)", self.app)
        settings_action.triggered.connect(self.show_settings)
        menu.addAction(settings_action)
        
        menu.addSeparator()
        
        quit_action = QAction("退出 (Quit)", self.app)
        quit_action.triggered.connect(self.quit_app)
        menu.addAction(quit_action)
        
        self.tray_icon.setContextMenu(menu)
        self.tray_icon.show()
        
    def show_settings(self):
        self.settings_window.show()
        self.settings_window.activateWindow()
        
    def show_notification(self, title, message):
        self.tray_icon.showMessage(title, message, QSystemTrayIcon.Information, 3000)
        
    def quit_app(self):
        self.tray_icon.hide()
        self.app.quit()
        sys.exit()

    def run(self):
        sys.exit(self.app.exec())

if __name__ == "__main__":
    smart_clip = SmartClipApp()
    smart_clip.run()
