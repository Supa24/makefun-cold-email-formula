from pathlib import Path

print(Path(__file__).with_name("cold-email.txt").read_text())
