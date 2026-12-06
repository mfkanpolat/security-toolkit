def encode(text):
    """Encode a UTF-8 string to hex."""
    return text.encode("utf-8").hex()

def decode(text):
    """Decode a hex string back to UTF-8 text."""
    data = bytes.fromhex(text)
    return data.decode("utf-8")

if __name__ == "__main__":
    choice = input("Encode (e) or decode (d)? ").strip().lower()
    text = input("Text: ")

    if choice == "e":
        print(encode(text))
    elif choice == "d":
        try:
            print(decode(text))
        except (ValueError, UnicodeDecodeError):
            print("Invalid hex input")
    else:
        print("Invalid choice")