# ==========================================================
# File: extract_zipcode.py
# Purpose: Extract U.S. ZIP codes (5-digit or ZIP+4)
#          from text using regex.
# ==========================================================

import re

def extract_zipcodes(text: str):
    """
    Extract all ZIP codes from a given text.
    Matches both:
      - 5-digit ZIPs (e.g., 12345)
      - ZIP+4 formats (e.g., 12345-6789)
    Returns a list of all found ZIP codes.
    """

    # Regex pattern for ZIP code (5 or 9 digits)
    pattern = re.compile(r"\b\d{5}(?:-\d{4})?\b")

    # Find all matches
    zipcodes = pattern.findall(text)
    return zipcodes


# ---- Example Usage ----
if __name__ == "__main__":
    examples = [
        "123 Main St, Springfield, IL 62704",
        "Send mail to 1600 Pennsylvania Ave NW, Washington, DC 20500-0003",
        "Company HQ: 1 Infinite Loop, Cupertino, CA 95014",
        "No zip code here",
        "Multiple zips: 60614, 60657-1234, and 94103"
    ]

    for line in examples:
        zips = extract_zipcodes(line)
        print(f"Text: {line}")
        print(f"Extracted ZIPs: {zips}")
        print("-" * 40)
