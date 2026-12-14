# Python QR Code Generator

A small Python script that turns any text or URL into a QR code image.

## Install

```bash
pip install -r requirements.txt
```

## Run

Ask for the text interactively:

```bash
python generate_qr.py
```

Or pass it on the command line, and choose where to save the PNG:

```bash
python generate_qr.py "https://example.com" -o my_qr.png
```

The default output file is `image.png`. Empty text is refused with a message instead of saving a useless QR code.

## Tests

```bash
python -m unittest discover tests
```

> The script is named `generate_qr.py`, not `qrcode.py`, because a file called `qrcode.py` would shadow the `qrcode` library.
