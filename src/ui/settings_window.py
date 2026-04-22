from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QFrame, QMessageBox, QListWidget, QAbstractItemView, QCheckBox
from core.config import load_config, save_config
from core.autostart import set_autostart

class Card(QFrame):
    def __init__(self, title_text, parent=None):
        super().__init__(parent)
        self.setObjectName("Card")
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(16, 16, 16, 16)
        self.layout.setSpacing(12)
        
        # Title
        self.title = QLabel(title_text)
        self.title.setProperty("heading", "h2")
        self.layout.addWidget(self.title)

    def add_widget(self, widget):
        self.layout.addWidget(widget)

class SettingsWindow(QMainWindow):
    def __init__(self, hotkey_service=None):
        super().__init__()
        self.hotkey_service = hotkey_service
        self.setWindowTitle("SmartClip - 设置")
        self.resize(600, 650)
        
        # Main widget and layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(24, 24, 24, 24)
        self.main_layout.setSpacing(16)
        
        self.config = load_config()
        self.setup_ui()
        
    def setup_ui(self):
        # Header
        header = QLabel("SmartClip 设置")
        header.setProperty("heading", "h1")
        self.main_layout.addWidget(header)
        
        # --- 基本设置 ---
        basic_card = Card("基本设置")
        
        self.autostart_checkbox = QCheckBox("开机自动启动")
        self.autostart_checkbox.setChecked(self.config.get("auto_start", False))
        
        shortcut_label = QLabel("智能提取快捷键")
        shortcut_label.setProperty("text_color", "secondary")
        self.shortcut_input = QLineEdit()
        self.shortcut_input.setText(self.config.get("shortcut", "ctrl+shift+c"))
        self.shortcut_input.setPlaceholderText("例如: ctrl+shift+c")
        
        basic_card.add_widget(self.autostart_checkbox)
        basic_card.add_widget(shortcut_label)
        basic_card.add_widget(self.shortcut_input)
        self.main_layout.addWidget(basic_card)
        
        # --- 提取优先级设置 ---
        priority_card = Card("提取优先级匹配 (上下拖拽排序)")
        
        self.priority_list = QListWidget()
        self.priority_list.setDragDropMode(QAbstractItemView.InternalMove)
        self.priority_list.setStyleSheet("QListWidget { min-height: 140px; }")
        
        # 映射键值到显示名称
        self.type_to_name = {
            "url": "🔗 网页链接 (URL)",
            "email": "✉️ 电子邮箱 (Email)",
            "phone": "📱 手机号码 (Phone)",
            "qq": "🐧 QQ号码 (QQ)"
        }
        self.name_to_type = {v: k for k, v in self.type_to_name.items()}
        
        current_priority = self.config.get("priority", ["url", "email", "phone", "qq"])
        for p_type in current_priority:
            display_name = self.type_to_name.get(p_type, p_type)
            self.priority_list.addItem(display_name)
            
        priority_desc = QLabel("提示：正则层和 LLM 层都会严格遵守此优先级自上而下匹配。")
        priority_desc.setProperty("text_color", "secondary")
        priority_desc.setStyleSheet("font-size: 13px;")
            
        priority_card.add_widget(self.priority_list)
        priority_card.add_widget(priority_desc)
        self.main_layout.addWidget(priority_card)
        
        # --- LLM & 提取规则 ---
        llm_card = Card("LLM 智能提取配置")
        
        url_label = QLabel("API Base URL")
        url_label.setProperty("text_color", "secondary")
        self.url_input = QLineEdit()
        self.url_input.setText(self.config.get("llm_base_url", "https://api.openai.com/v1"))
        
        model_label = QLabel("模型名称 (Model name)")
        model_label.setProperty("text_color", "secondary")
        self.model_input = QLineEdit()
        self.model_input.setText(self.config.get("llm_model", "gpt-3.5-turbo"))
        
        api_label = QLabel("API Key")
        api_label.setProperty("text_color", "secondary")
        self.api_input = QLineEdit()
        self.api_input.setEchoMode(QLineEdit.Password)
        self.api_input.setText(self.config.get("llm_api_key", ""))
        self.api_input.setPlaceholderText("sk-...")
        
        llm_card.add_widget(url_label)
        llm_card.add_widget(self.url_input)
        llm_card.add_widget(model_label)
        llm_card.add_widget(self.model_input)
        llm_card.add_widget(api_label)
        llm_card.add_widget(self.api_input)
        
        # 保存按钮
        save_btn = QPushButton("保存设置")
        save_btn.setObjectName("PrimaryButton")
        save_btn.clicked.connect(self.save_settings)
        
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(save_btn)
        btn_layout.addStretch()
        
        btn_container = QWidget()
        btn_container.setLayout(btn_layout)
        btn_container.setContentsMargins(0, 0, 0, 0)
        
        llm_card.add_widget(btn_container)
        
        self.main_layout.addWidget(llm_card)
        self.main_layout.addStretch()
        
    def save_settings(self):
        self.config["shortcut"] = self.shortcut_input.text()
        self.config["auto_start"] = self.autostart_checkbox.isChecked()
        self.config["llm_base_url"] = self.url_input.text()
        self.config["llm_model"] = self.model_input.text()
        self.config["llm_api_key"] = self.api_input.text()
        
        # Apply autostart logic via registry
        set_autostart(self.config["auto_start"])
        
        # Save Priority list
        new_priority = []
        for i in range(self.priority_list.count()):
            text_val = self.priority_list.item(i).text()
            new_priority.append(self.name_to_type.get(text_val, text_val))
            
        self.config["priority"] = new_priority
        save_config(self.config)
        
        # If hotkey binding changed
        if self.hotkey_service:
            self.hotkey_service.restart_hooks()
            
        QMessageBox.information(self, "成功", "设置已保存生效！", QMessageBox.Ok)