import hashlib
import os
from itertools import zip_longest

# Fields that come from files (in the order they appear in checksumFields)
FILE_FIELDS = [
    "FirstName",              # firstname.txt
    "LastName",               # lastname.txt
    "Email",                  # email.txt
    "countryC",               # countryC.txt
    "Title",                  # Title.txt
    "cXCiscoCertStatus",      # cXCiscoCertStatus.txt
    "ciscoCertificationGoal", # ciscoCertificationGoal.txt
]

# Maps field name -> filename
FILE_MAP = {
    "FirstName": "firstname.txt",
    "LastName": "lastname.txt",
    "Email": "email.txt",
    "countryC": "countryC.txt",
    "Title": "Title.txt",
    "cXCiscoCertStatus": "cXCiscoCertStatus.txt",
    "ciscoCertificationGoal": "ciscoCertificationGoal.txt",
}

# Fixed values (not from files)
FIXED_VALUES = {
    "personCompany": "hackerone",
    "governmentAffiliation": "no",
    "formid": "6502",
    "lpId": "12601",
}

# Empty fields (always blank)
EMPTY_FIELDS = [
    "Opt-In",
    "utmCampaignlastdatetime",
    "utmCampaignlast",
    "utmCampaignfirst",
    "utmSourcefirst",
    "utmMediumfirst",
    "utmCampaign",
    "utmSource",
    "utmMedium",
]

# The exact order used in the checksum (20 fields)
CHECKSUM_ORDER = [
    "FirstName",
    "LastName",
    "Email",
    "countryC",
    "personCompany",
    "Title",
    "cXCiscoCertStatus",
    "ciscoCertificationGoal",
    "governmentAffiliation",
    "Opt-In",
    "utmCampaignlastdatetime",
    "utmCampaignlast",
    "utmCampaignfirst",
    "utmSourcefirst",
    "utmMediumfirst",
    "utmCampaign",
    "utmSource",
    "utmMedium",
    "formid",
    "lpId",
]


def read_lines(filename):
    """Read non-empty lines from a file, stripping whitespace."""
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Missing file: {filename}")
    with open(filename, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f if line.strip() != ""]


def main():
    # Read all files
    file_values = {}
    for field in FILE_FIELDS:
        filename = FILE_MAP[field]
        file_values[field] = read_lines(filename)
        print(f"{filename}: {len(file_values[field])} values")

    # Check all files have the same number of lines
    lengths = {f: len(v) for f, v in file_values.items()}
    if len(set(lengths.values())) != 1:
        print("\nERROR: Files do not have the same number of lines:")
        for f, n in lengths.items():
            print(f"  {FILE_MAP[f]}: {n} lines")
        return

    count = next(iter(lengths.values()))
    print(f"\nPairing {count} combinations (line 1 from each file, line 2, ...)\n")

    output_lines = []

    for i in range(count):
        # Build the field->value map for this row
        row = {}
        for field in FILE_FIELDS:
            row[field] = file_values[field][i]
        row.update(FIXED_VALUES)
        for field in EMPTY_FIELDS:
            row[field] = ""

        # Build the concatenated string in checksum order
        concatenated = "|".join(row[f] for f in CHECKSUM_ORDER)
        checksum = hashlib.sha256(concatenated.encode("utf-8")).hexdigest()

        output_lines.append(checksum)
        print(f"[{i+1}] {checksum}")
        print(f"     {concatenated}")

    # Write checksums to file
    out_file = "checksums.txt"
    with open(out_file, "w", encoding="utf-8") as f:
        for c in output_lines:
            f.write(c + "\n")

    print(f"\nWrote {len(output_lines)} checksums to {out_file}")


if __name__ == "__main__":
    main()
