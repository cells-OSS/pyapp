import subprocess
import os

name = input("Name: ")
path = input("Path: ")
iconQ = input("Do you want to give it an icon(y/N): ")

if iconQ.lower == "y":
    icon_path = input("Icon path: ")

term = input("Do you want to run this app in a terminal(y/N): ")

if term.lower == "y":
    terminal = "True"
else:
    terminal = "False"

if iconQ.lower == "y":
    entry = f"""
[Desktop Entry]
Encoding=UTF-8
Version=1.0
Type=Application
Terminal={terminal}
Exec={path}
Name={name}
Icon={icon_path}
"""
else:
    entry = f"""
[Desktop Entry]
Encoding=UTF-8
Version=1.0
Type=Application
Terminal={terminal}
Exec={path}
Name={name}
"""

app_dir = os.path.expanduser("~/.local/share/applications")

app_path = os.path.join(app_dir, name + ".desktop")

with open(app_path, "wb") as desktopFile:
    desktopFile.write(entry.encode())