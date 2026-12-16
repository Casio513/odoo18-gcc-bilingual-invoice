# Odoo 18 GCC Bilingual Tax Invoice & ZATCA Phase 1 QR (`gcc_bilingual_invoice`)

Production-ready **Odoo 18.0** accounting module that generates a clean **English / Arabic (RTL) Tax Invoice QWeb PDF** with an embedded **ZATCA Phase 1 TLV QR code** (Tags 1–5) for Saudi Arabia, UAE, and GCC deployments.

> **Rendered Sample PDF:** [Download `sample_bilingual_invoice.pdf`](sample_bilingual_invoice.pdf)

![GCC Bilingual Tax Invoice Sample](sample_bilingual_invoice.png)

## Key Features

- **Native RTL Arabic Support**: Properly shaped Arabic typography (`DejaVu Sans` / `Amiri`) with explicit `dir="rtl"` containers, clean BiDi separation for VAT/TRN numbers, and QtWebKit-safe table layouts with zero overlap across Odoo 18 document themes (`o_ignore_layout_styling`).
- **Pure-Python ZATCA Phase 1 QR (Tags 1–5)**: UTF-8 byte-length TLV encoding for Seller Name, Seller VAT/TRN, ISO 8601 UTC timestamp, Total incl. VAT, and VAT Total—rendered via Odoo's built-in barcode engine and embedded inline as a PNG data URI (zero external QR dependencies or loopback fetch issues).
- **Strict Odoo 18.0 Conventions**: Uses modern `invisible`/`readonly` expressions (zero deprecated `attrs` or `states`), `t-out` QWeb directives, and clean `account.move` / `res.company` inheritance.
- **Automated Unit Tests**: Verified end-to-end with Odoo's `TransactionCase` test suite (`0 failed, 0 error(s)`) covering UTF-8 Arabic TLV round-trip decoding and QWeb report rendering.
- **Bilingual Invoice & Company Fields**:
  - `account.move.x_arabic_customer_name` — Arabic customer/company name printed in RTL.
  - `account.move.x_gcc_invoice_note_ar` — Arabic invoice note or bank transfer instructions.
  - `account.move.x_zatca_qr_str` / `x_zatca_qr_image` — Computed Base64 TLV payload and live QR preview in the **GCC Bilingual / ZATCA** tab.
  - `res.company.x_arabic_name` — Optional Arabic legal name displayed in the RTL supplier block.

## Quick Start (3 Steps)

```bash
docker compose up -d --build
docker compose exec odoo odoo -d odoo18_demo -i account,gcc_bilingual_invoice --stop-after-init
docker compose exec odoo odoo -d odoo18_demo --http-port=8070 --test-tags /gcc_bilingual_invoice --stop-after-init
```

Open `http://localhost:8069` (`odoo18_demo`, `admin` / `admin`), open any customer invoice, populate the **GCC Bilingual / ZATCA** tab, and print **GCC Bilingual Tax Invoice / فاتورة ضريبية**.

## Module Structure

```text
addons/gcc_bilingual_invoice/
├── __init__.py
├── __manifest__.py
├── models/account_move.py           # Arabic fields + pure-Python ZATCA Phase 1 TLV QR
├── views/account_move_views.xml     # Strict Odoo 18.0 form tab (no attrs/states)
├── report/bilingual_invoice_report.xml  # Bilingual EN/AR RTL A4 QWeb PDF template
└── tests/test_zatca_qr.py           # Automated UTF-8 TLV & QWeb report tests
```

## License

LGPL-3
