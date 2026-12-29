from urllib.parse import unquote
import os

files = [
    "email.txt",
    "Title.txt",
    "countryC.txt",
    "firstname.txt",
    "ciscoCertificationGoal.txt",
    "cXCiscoCertStatus.txt",
    "lastname.txt"
]

for filename in files:
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    decoded = unquote(content)

    output_file = filename.replace(".txt", "-urlDecoded.txt")

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(decoded)

    print(f"[+] Saved: {output_file}")

print("\nAll files decoded successfully. Originals preserved.")
