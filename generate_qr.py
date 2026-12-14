import argparse

import qrcode


def make_qr(text, path="image.png"):
    """Save a QR code for `text` as a PNG at `path`. Raises ValueError for empty text."""
    if not text.strip():
        raise ValueError("Nothing to encode: the text is empty")
    image = qrcode.make(text)
    image.save(path)
    return path


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Turn text or a URL into a QR code image.")
    parser.add_argument("text", nargs="?", help="what to encode; asked for interactively if left out")
    parser.add_argument("-o", "--output", default="image.png", help="where to save the PNG (default: image.png)")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    text = args.text
    if text is None:
        print("========= Simple code to generate qr code =========")
        text = input("Enter anything you want to convert it to qr code:")
    try:
        make_qr(text, args.output)
    except ValueError as error:
        print(error)
        return 1
    print(f"Your Qr code is generated successfully: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
