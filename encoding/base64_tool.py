import base64


def encode(text):
    """Encode a UTF-8 string to Base64."""
    data = text.encode("utf-8")
    encoded = base64.b64encode(data)
    # Base64 output only contains ASCII characters
    return encoded.decode("ascii")


def decode(text):
    """Decode a Base64 string back to UTF-8 text."""
    data = base64.b64decode(text)
    return data.decode("utf-8")


if __name__ == "__main__":
    choice = input("Encode (e) or decode (d)? ").strip().lower()
    text = input("Text: ")

    if choice == "e":
        print(encode(text))
    elif choice == "d":
        print(decode(text))
    else:
        print("Invalid choice")