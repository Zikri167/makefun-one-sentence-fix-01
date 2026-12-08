import os

SENTENCE = "Never claim done until you run the project's tests or build after your last edit, quote the passing output as proof, and name every check you could not run."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
