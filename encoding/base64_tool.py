import base64
import binascii


def encode(text):
    """Encode a UTF-8 string to Base64."""
    data = text.encode("utf-8")
    encoded = base64.b64encode(data)
    # Base64 output only contains ASCII characters
    return encoded.decode("ascii")


def decode(text):
    """Decode a Base64 string back to UTF-8 text."""
    data = base64.b64decode(text, validate=True)
    return data.decode("utf-8")


if __name__ == "__main__":
    choice = input("Encode (e) or decode (d)? ").strip().lower()
    text = input("Text: ")

    if choice == "e":
        print(encode(text))
    elif choice == "d":
        try:
            print(decode(text))
        except (binascii.Error, UnicodeDecodeError):
            print("Invalid Base64 input")
    else:
        print("Invalid choice")