def encode(text):
    """Encode a UTF-8 string to space-separated 8-bit binary."""
    data = text.encode("utf-8")
    bits = []
    for b in data:
        bits.append(format(b, "08b"))
    return " ".join(bits)

def decode(text):
    """Decode space-separated 8-bit binary back to UTF-8 text."""
    values = []
    for chunk in text.split():
        if len(chunk) != 8:
            raise ValueError("each byte must be 8 bits")
        values.append(int(chunk, 2))
    return bytes(values).decode("utf-8")

if __name__ == "__main__":
    choice = input("Encode (e) or decode (d)? ").strip().lower()
    text = input("Text: ")

    if choice == "e":
        print(encode(text))
    elif choice == "d":
        try:
            print(decode(text))
        except (ValueError, UnicodeDecodeError):
            print("Invalid binary input")
    else:
        print("Invalid choice")