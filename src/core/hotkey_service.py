import keyboard
import pyperclip
from PySide6.QtCore import QObject, Signal, QThread
from core.config import load_config
from core.extractor import do_extract

class Worker(QObject):
    finished = Signal(str, str) # title, message
    
    def process_clipboard(self):
        text = pyperclip.paste()
        try:
            # 尝试提取
            new_text = do_extract(text)
            if new_text and new_text != text:
                pyperclip.copy(new_text)
                # 截断太长的通知文字
                display_text = new_text if len(new_text) < 30 else new_text[:27] + "..."
                self.finished.emit("智能提取成功", f"结果: {display_text}")
        except Exception as e:
            self.finished.emit("智能提取失败", str(e))

class HotkeyService(QObject):
    notification_signal = Signal(str, str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # 将工作放入独立线程，防止阻塞 PySide 的主事件循环或者系统钩子线程
        self.worker = Worker()
        self.thread = QThread()
        self.worker.moveToThread(self.thread)
        self.worker.finished.connect(self.notify)
        self.thread.start()
        
        self.setup_hotkey()
        
    def setup_hotkey(self):
        config = load_config()
        shortcut = config.get("shortcut", "ctrl+shift+c")
        try:
            keyboard.unhook_all()
            keyboard.add_hotkey(shortcut, self.worker.process_clipboard)
        except Exception as e:
            print(f"Failed to bind hotkey '{shortcut}': {e}")
            
    def restart_hooks(self):
        self.setup_hotkey()

    def notify(self, title, message):
        self.notification_signal.emit(title, message)
