from pathlib import Path

relative_path = Path("data/raw_data.txt")

print("Relative path:", relative_path)
print("Absolute path:", relative_path.resolve())