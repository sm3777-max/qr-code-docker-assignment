# main.py
import qrcode
import argparse
import os
import sys
from datetime import datetime

def generate_qr_code(url, output_dir="qr_codes"):
    """Generates a QR code from a given URL and saves it."""
    try:
        if not os.path.exists(output_dir):
            print(f"Creating directory: {output_dir}")
            os.makedirs(output_dir)

        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"qr_code_{timestamp}.png"
        filepath = os.path.join(output_dir, filename)
        img.save(filepath)

        print(f"✅ Successfully generated QR code for '{url}'")
        print(f"   Saved to: {filepath}")

    except Exception as e:
        print(f"❌ Error generating QR code: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a QR code from a URL.")
    parser.add_argument("--url", type=str, required=True, help="The URL to encode in the QR code.")
    args = parser.parse_args()

    generate_qr_code(args.url)