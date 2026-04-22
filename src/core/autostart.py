import os
import sys
import winreg

APP_NAME = "SmartClip"

def set_autostart(enable: bool):
    """设置或取消 Windows 开机自启 (通过注册表)"""
    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Run",
            0,
            winreg.KEY_ALL_ACCESS
        )
        
        if enable:
            # 判断是否被 PyInstaller 打包成单文件 exe
            if getattr(sys, 'frozen', False):
                app_path = f'"{sys.executable}"'
            else:
                # 仍在开发模式下运行 main.py
                main_script = os.path.abspath(sys.argv[0])
                app_path = f'"{sys.executable}" "{main_script}"'
            
            winreg.SetValueEx(key, APP_NAME, 0, winreg.REG_SZ, app_path)
        else:
            try:
                winreg.DeleteValue(key, APP_NAME)
            except FileNotFoundError:
                pass  # 原本就不存在
                
        winreg.CloseKey(key)
        return True
    except Exception as e:
        print(f"Failed to change autostart settings: {e}")
        return False
