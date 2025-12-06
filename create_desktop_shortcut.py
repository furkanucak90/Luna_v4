import os
import sys
import winshell
from win32com.client import Dispatch

def create_shortcut():
    desktop = winshell.desktop()
    path = os.path.join(desktop, "Luna Asistan.lnk")

    target = sys.executable  # Python executable
    script = os.path.join(os.getcwd(), "start_luna.py")

    icon = None  # istersen ikon ekleyebiliriz

    shell = Dispatch('WScript.Shell')
    shortcut = shell.CreateShortCut(path)
    shortcut.Targetpath = target
    shortcut.Arguments = f'"{script}"'
    shortcut.WorkingDirectory = os.getcwd()
    shortcut.IconLocation = icon if icon else target
    shortcut.save()

    print("✨ Masaüstü kısayolu oluşturuldu: Luna Asistan.lnk")


if __name__ == "__main__":
    create_shortcut()
