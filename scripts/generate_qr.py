#!/usr/bin/env python3
"""
Generate print-ready QR codes for the Unity in the Community Day campaign.

Usage:
    python scripts/generate_qr.py                          # regenerate both QRs with defaults
    python scripts/generate_qr.py "https://www.gofundme.com/f/YOUR-LIVE-SLUG"
                                                           # regenerate the DONATION QR with the live campaign URL

Requires: pip install "qrcode[pil]"
Outputs (repo root / qr/):
    qr/gofundme-donation-qr.png   - donation QR (defaults to placeholder until live URL is given)
    qr/github-repo-qr.png         - points to this GitHub repository
"""

import os
import sys

import qrcode
from qrcode.constants import ERROR_CORRECT_H

HERE = os.path.dirname(os.path.abspath(__file__))
QR_DIR = os.path.normpath(os.path.join(HERE, "..", "qr"))

# ---------------------------------------------------------------------------
# PLACEHOLDER: the live GoFundMe campaign URL does not exist yet.
# The moment the campaign is live, regenerate with ONE command:
#     python scripts/generate_qr.py "https://www.gofundme.com/f/YOUR-LIVE-SLUG"
# Do NOT print signage with the placeholder QR code.
# ---------------------------------------------------------------------------
PLACEHOLDER_DONATION_URL = "https://gofund.me/PLACEHOLDER-UNITY-DAY"
GITHUB_REPO_URL = "https://github.com/kaleabewold24-stack/life-within-you-unity-day-gofundme"

BOX_SIZE = 40  # pixels per module; final images are well over 1000px
BORDER = 4  # quiet-zone modules (print-safe margin)


def make_qr(data: str, out_path: str) -> None:
    qr = qrcode.QRCode(
        version=None,  # auto-fit
        error_correction=ERROR_CORRECT_H,  # 30% damage tolerance (print-friendly)
        box_size=BOX_SIZE,
        border=BORDER,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    img.save(out_path, "PNG", dpi=(300, 300))
    print(f"wrote {out_path}  ({img.size[0]}x{img.size[1]} px)  ->  {data}")


def main() -> None:
    os.makedirs(QR_DIR, exist_ok=True)

    donation_url = sys.argv[1].strip() if len(sys.argv) > 1 else PLACEHOLDER_DONATION_URL
    if donation_url == PLACEHOLDER_DONATION_URL:
        print("NOTE: using PLACEHOLDER donation URL - do not print this QR for the event.")

    make_qr(donation_url, os.path.join(QR_DIR, "gofundme-donation-qr.png"))
    make_qr(GITHUB_REPO_URL, os.path.join(QR_DIR, "github-repo-qr.png"))


if __name__ == "__main__":
    main()
