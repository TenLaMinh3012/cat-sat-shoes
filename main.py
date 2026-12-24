"""Write the cat-on-shoes excuse to entry.txt."""
import os
TEXT = "Running late: my cat is sitting on my shoes making direct eye contact, and moving her now would violate several treaties I signed at 2 a.m."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(TEXT)
