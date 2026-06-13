import os

chrome_path = os.path.expanduser(
    "~/.config/google-chrome"
)

if os.path.exists(chrome_path):
    print("Chrome Installed")
else:
    print("Chrome Not Found")
