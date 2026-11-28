from pathlib import Path

backup = Path("backup")

if not backup.exists():
    backup.mkdir()
    print("backup folder created!")

print("Folder exists:", backup.exists())