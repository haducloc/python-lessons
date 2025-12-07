# ===============================================
# File: split_fullname.py
# Purpose: Practice splitting full names into
#          first, middle, and last names.
# ===============================================

def split_full_name(full_name: str):
    """
    Split a full name into first, middle, and last components.
    Handles 2-part, 3-part, or multi-part names gracefully.
    """
    parts = full_name.strip().split()

    if len(parts) == 0:
        return "", "", ""
    elif len(parts) == 1:
        return parts[0], "", ""
    elif len(parts) == 2:
        first, last = parts
        return first, "", last
    else:
        first = parts[0]
        last = parts[-1]
        middle = " ".join(parts[1:-1])
        return first, middle, last


# ---- Example Usage ----
if __name__ == "__main__":
    # Try a few sample names
    samples = [
        "John Doe",
        "John Michael Doe",
        "Mary Jane Watson Parker",
        "Prince",
        "  Alice   Johnson  ",
        ""
    ]

    for name in samples:
        first, middle, last = split_full_name(name)
        print(f"Full name: '{name}'")
        print(f"  First : {first}")
        print(f"  Middle: {middle}")
        print(f"  Last  : {last}")
        print("-" * 40)
