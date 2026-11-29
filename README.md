# Unity in the Community Day — GoFundMe Campaign Kit

Everything needed to launch the **Life Within You** GoFundMe campaign for **Unity in the Community Day** (Sunday, November 30, 2026), in partnership with **Unity Rage Room**.

> ⚠️ **There is no live campaign yet.** GoFundMe has no public API for creating campaigns, so nothing here creates the page for you — follow the steps below. Any URL in this repo is a **placeholder** until you create the campaign yourself.

## 📦 What's in this kit

| File | Purpose |
|---|---|
| `STRATEGY_BRIEF.md` | Research-backed strategy: goal, titles, story structure, tiers, posting cadence, event-day promotion plan |
| `GOFUNDME_PAGE_CONTENT.md` | Copy-paste-ready campaign title options, full story text, category, cover-image guidance, launch checklist |
| `mockup/gofundme-page-mockup.html` | Self-contained visual mockup of the campaign page (open in any browser) |
| `qr/*.png.b64` | Base64 payloads of the two QR PNGs (see "About the QR PNG files" below) |
| `scripts/generate_qr.py` | Regenerates both QR code PNGs — use it to swap in the live campaign URL |
| `scripts/materialize-qr-pngs.yml` | Optional GitHub Actions workflow that decodes the `.b64` payloads into PNGs inside the repo |

**Recommended goal: $5,000** · **Recommended title: "Unity in the Community Day"** — rationale in the strategy brief.

### About the QR PNG files

The two print-ready QR PNGs (`gofundme-donation-qr.png`, 1640×1640 · `github-repo-qr.png`, 2280×2280 — both 300 DPI) are stored in this repo as base64 text (`qr/*.png.b64`) because the tooling used to publish this kit could only push text. Two ways to get the real PNGs:

- **Locally (recommended):** clone the repo and run `python scripts/generate_qr.py` — it recreates both PNGs from scratch (they're deterministic), or decode the payloads with `base64 -d qr/gofundme-donation-qr.png.b64 > qr/gofundme-donation-qr.png`.
- **In the repo:** copy `scripts/materialize-qr-pngs.yml` to `.github/workflows/` (easiest via the GitHub web UI: open the file → Edit → rename the path to `.github/workflows/materialize-qr-pngs.yml` → Commit). The workflow auto-runs, decodes the PNGs, commits them, and removes the `.b64` files.

## 🚀 Step-by-step: launch the campaign

1. **Create the campaign.** Go to [gofundme.com/create](https://www.gofundme.com/create).
   - Title: paste your pick from `GOFUNDME_PAGE_CONTENT.md` §1 (recommended: *Unity in the Community Day*)
   - Category: *Community & Neighbors* — or set up as a verified **Charity fundraiser** if Life Within You's 501(c)(3) details are ready (tax-deductible donations + verified badge)
   - Goal: **$5,000** (adjustable later)
   - Story: paste the full text from `GOFUNDME_PAGE_CONTENT.md` §2
   - Cover image: follow the guidance in `GOFUNDME_PAGE_CONTENT.md` §4 (real photo, not a logo)
2. **Set up withdrawals** to Life Within You's bank account right away — first transfers take 2–5 business days.
3. **Copy your live URL.** GoFundMe gives you a link like `https://www.gofundme.com/f/your-slug`.
4. **Regenerate the donation QR** with the real URL (next section).
5. **Seed it.** Get 3–5 donations from board members/volunteers before public promotion — nobody likes giving first.
6. **Promote.** Follow the timeline in `STRATEGY_BRIEF.md` §5–6 (day-before posts, event-day updates every 60–90 min, thank-you post Dec 1).

## 🔳 QR codes

### (a) Donation QR — regenerate with the live URL (ONE command)

`qr/gofundme-donation-qr.png` currently encodes the placeholder `https://gofund.me/PLACEHOLDER-UNITY-DAY`. **Do not print it as-is.** The moment your campaign is live, run:

```bash
pip install "qrcode[pil]"        # one-time, if not already installed
python scripts/generate_qr.py "https://www.gofundme.com/f/YOUR-LIVE-SLUG"
```

This overwrites `qr/gofundme-donation-qr.png` with a high-resolution (≥1000px, 300 DPI, high error-correction) QR pointing at your real campaign. Verify by scanning it with your phone — it should open **your** live page.

### (b) Repository QR

`qr/github-repo-qr.png` already points to this repo — no action needed. Regenerate both any time with `python scripts/generate_qr.py` (no arguments).

### Printing signage

- Minimum QR size **1.5–2 inches** on letter paper; scale up for posters. Always test-scan the printed sign.
- Add the words **"Scan to Donate"** next to every code, and the short URL underneath for non-scanners.
- Place at eye level: entrance/registration, smash-room exit, refreshment table. Full placement plan: `STRATEGY_BRIEF.md` §6.
- GoFundMe also offers a built-in QR poster: *Your fundraisers → Share fundraiser → QR Code* — a good backup.

## 🗓️ Event-day quick reference

- **8:00 AM** — "TODAY'S THE DAY" post + link
- **Every 60–90 min** — GoFundMe update + social post (milestones, photos, smash clips)
- **All day** — volunteers carry the QR; announce progress from the floor
- **Close** — announce the total live
- **Dec 1** — thank-you update with photos and what the money will fund

---

*Prepared November 29, 2026 · Life Within You × Unity Rage Room*
