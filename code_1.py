data = "-57-36-57-37-2i-3k-5r-22-3a-4u-2l-2u-36-18"
parts = data.strip("-").split("-")

ascii_chars = []
positional_codes = []

for part in parts:
    if part.isdigit():
        val = int(part)
        if 32 <= val <= 126:
            ascii_chars.append(chr(val))
        else:
            ascii_chars.append(".")  # untuk non-printable
    elif len(part) == 2 and part[0].isdigit() and part[1].isalpha():
        positional_codes.append(part)
    else:
        ascii_chars.append("?")

print("ASCII converted:", "".join(ascii_chars))
print("Positional codes:", positional_codes)
