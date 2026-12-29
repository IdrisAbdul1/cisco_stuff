import hashlib
import os
from urllib.parse import unquote_plus

FILE_FIELDS = [
    "FirstName",
    "LastName",
    "Email",
    "countryC",
    "Title",
    "cXCiscoCertStatus",
    "ciscoCertificationGoal",
]

FILE_MAP = {
    "FirstName": "firstname.txt",
    "LastName": "lastname.txt",
    "Email": "email.txt",
    "countryC": "countryC.txt",
    "Title": "Title.txt",
    "cXCiscoCertStatus": "cXCiscoCertStatus.txt",
    "ciscoCertificationGoal": "ciscoCertificationGoal.txt",
}

FIXED_VALUES = {
    "personCompany": "hackerone",
    "governmentAffiliation": "no",
    "formid": "6502",
    "lpId": "12601",
}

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

CHECKSUM_ORDER = [
    "FirstName", "LastName", "Email", "countryC", "personCompany",
    "Title", "cXCiscoCertStatus", "ciscoCertificationGoal",
    "governmentAffiliation", "Opt-In", "utmCampaignlastdatetime",
    "utmCampaignlast", "utmCampaignfirst", "utmSourcefirst",
    "utmMediumfirst", "utmCampaign", "utmSource", "utmMedium",
    "formid", "lpId",
]


def read_lines(filename):
    """Read all lines, preserving blank lines and stripping only the line ending."""
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Missing file: {filename}")
    with open(filename, "r", encoding="utf-8") as f:
        # Only strip the newline, keep everything else (including blank lines)
        return [line.rstrip("\n").rstrip("\r") for line in f]


def maybe_decode(value, do_decode):
    """URL-decode if requested; otherwise return as-is."""
    if do_decode:
        return unquote_plus(value)
    return value


def main():
    # --- Configuration ---
    # Set to True if your input files contain URL-encoded values
    # (e.g. "mildrededwards67%40gmail.com" or "web+security").
    # Set to False if your files contain already-decoded values.
    DECODE_URL = True

    # If True, strips leading/trailing whitespace from each value.
    # Leave False if your values legitimately contain spaces at the edges.
    STRIP_WHITESPACE = False

    # --- Read files ---
    file_values = {}
    for field in FILE_FIELDS:
        filename = FILE_MAP[field]
        file_values[field] = read_lines(filename)
        print(f"{filename}: {len(file_values[field])} lines")

    # --- Check equal line counts ---
    lengths = {f: len(v) for f, v in file_values.items()}
    if len(set(lengths.values())) != 1:
        print("\nERROR: Files have different line counts:")
        for f, n in lengths.items():
            print(f"  {FILE_MAP[f]}: {n}")
        return

    count = next(iter(lengths.values()))
    print(f"\nPairing {count} combinations\n")

    output_checksums = []
    output_rows = []

    for i in range(count):
        row = {}
        for field in FILE_FIELDS:
            val = file_values[field][i]
            val = maybe_decode(val, DECODE_URL)
            if STRIP_WHITESPACE:
                val = val.strip()
            row[field] = val

        row.update(FIXED_VALUES)
        for field in EMPTY_FIELDS:
            row[field] = ""

        concatenated = "|".join(row[f] for f in CHECKSUM_ORDER)
        checksum = hashlib.sha256(concatenated.encode("utf-8")).hexdigest()

        output_checksums.append(checksum)
        output_rows.append(concatenated)

        print(f"[{i+1}] {checksum}")
        print(f"     {concatenated}")

    with open("checksums.txt", "w", encoding="utf-8") as f:
        for c in output_checksums:
            f.write(c + "\n")

    with open("concatenated.txt", "w", encoding="utf-8") as f:
        for r in output_rows:
            f.write(r + "\n")

    print(f"\nWrote {len(output_checksums)} checksums to checksums.txt")
    print(f"Wrote {len(output_rows)} concatenated strings to concatenated.txt")


if __name__ == "__main__":
    main()