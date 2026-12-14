import qrcode


def make_qr(text, path="image.png"):
    """Save a QR code for `text` as a PNG at `path`."""
    image = qrcode.make(text)
    image.save(path)
    return path


def main():
    print("========= Simple code to generate qr code =========")
    text = input("Enter anything you want to convert it to qr code:")
    make_qr(text)
    print("Your Qr code is generated successfully")


if __name__ == "__main__":
    main()
