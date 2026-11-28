from pathlib import Path

notes = Path("notes.txt")

if not notes.exists():
    notes.write_text("Hello Pathlib - Day 11 Task 2")

print("File size:", notes.stat().st_size, "bytes")
print("Suffix:", notes.suffix)
print("File exists:", notes.exists())