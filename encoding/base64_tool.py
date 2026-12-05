import base64


def encode(text):
    data = text.encode("utf-8")          # metni byte'lara çevir
    encoded = base64.b64encode(data)     # byte'ları Base64'e çevir
    return encoded.decode("ascii")       # sonucu tekrar metne çevir


def decode(text):
    data = base64.b64decode(text)        # Base64'ü çöz, byte'ları al
    return data.decode("utf-8")          # byte'ları metne çevir


if __name__ == "__main__":
    choice = input("Encode (e) or decode (d)? ").strip().lower()
    text = input("Text: ")

    if choice == "e":
        print(encode(text))
    elif choice == "d":
        print(decode(text))
    else:
        print("Invalid choice")