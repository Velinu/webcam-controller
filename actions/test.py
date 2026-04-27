import subprocess

def open_firefox():
    subprocess.call(["firefox", "-start-maximize"])

def change_workspace():
    subprocess.run(["hyprctl", "dispatch", "workspace", "1"])

def change_workspace2():
    subprocess.run(["hyprctl", "dispatch", "workspace", "2"])

def kill_firefox():
    subprocess.run(["kill", "firefox"])
