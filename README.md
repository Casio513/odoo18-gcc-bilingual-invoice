# GCC Bilingual Tax Invoice & ZATCA Phase 1 QR (Odoo 18.0)

An Odoo 18.0 portfolio module (`gcc_bilingual_invoice`) that delivers a clean, bilingual **English / Arabic (RTL)** Tax Invoice QWeb PDF report with an automatically generated **ZATCA Phase 1 TLV QR code** (Tags 1–5) for GCC businesses (Saudi Arabia, UAE, Bahrain, Oman, Qatar, Kuwait).

## Key Features

- **Strict Odoo 18.0 Compliance**: Uses modern `invisible`/`readonly` view expressions (no deprecated `attrs` or `states`), `t-out` QWeb directives, and clean `account.move` inheritance.
- **Bilingual English / Arabic (RTL) PDF Layout**:
  - Dedicated RTL sections (`dir="rtl"`) with proper Arabic typography (`Noto Sans Arabic` / `DejaVu Sans`) rendered cleanly by `wkhtmltopdf` with zero overlap.
  - Bilingual column headers, seller & customer blocks, VAT breakdown, totals summary, and Arabic note callout.
  - Supports both Tax Invoices (`out_invoice`) and Tax Credit Notes (`out_refund`).
- **ZATCA Phase 1 TLV QR Code (Tags 1–5)**:
  - UTF-8 byte-length TLV encoding for Seller Name (Tag 1), Seller VAT/TRN (Tag 2), ISO 8601 UTC Timestamp (Tag 3), Invoice Total incl. VAT (Tag 4), and VAT Total (Tag 5).
  - Embedded directly as a PNG data URI via Odoo's built-in barcode engine (no external QR library or loopback HTTP fetch failures).
- **Custom Invoice & Company Fields**:
  - `account.move.x_arabic_customer_name`: Arabic customer/company name printed in RTL.
  - `account.move.x_gcc_invoice_note_ar`: Arabic invoice note or payment instructions.
  - `account.move.x_zatca_qr_str` / `x_zatca_qr_image`: Computed Base64 TLV payload and live QR preview in the **GCC Bilingual / ZATCA** tab.
  - `res.company.x_arabic_name`: Optional Arabic legal name rendered in the RTL supplier section.

## Sample Output

- **Sample Rendered PDF**: [sample_bilingual_invoice.pdf](sample_bilingual_invoice.pdf)
- **Page 1 Preview**:

![GCC Bilingual Tax Invoice Sample](sample_bilingual_invoice.png)

## Quick Start (Docker Compose)

1. Start PostgreSQL 16 and Odoo 18:

```bash
docker compose up -d --build
```

2. Initialize a fresh demo database with `account` and `gcc_bilingual_invoice`:

```bash
docker compose exec odoo odoo -d odoo18_demo -i account,gcc_bilingual_invoice --stop-after-init
```

3. Open Odoo in your browser at `http://localhost:8069` and sign in (`admin` / `admin` on the `odoo18_demo` database).

4. Open any customer invoice (**Accounting → Customers → Invoices**), fill in the **GCC Bilingual / ZATCA** tab (`Customer Name (Arabic)` and `Invoice Note (Arabic)`), and click **Print → GCC Bilingual Tax Invoice / فاتورة ضريبية**.

## Module Structure

```text
.
├── Dockerfile
├── docker-compose.yml
├── config/
│   └── odoo.conf
├── addons/
│   └── gcc_bilingual_invoice/
│       ├── __init__.py
│       ├── __manifest__.py
│       ├── models/
│       │   ├── __init__.py
│       │   └── account_move.py
│       ├── views/
│       │   └── account_move_views.xml
│       ├── report/
│       │   └── bilingual_invoice_report.xml
│       └── tests/
│           ├── __init__.py
│           └── test_zatca_qr.py
├── sample_bilingual_invoice.pdf
└── sample_bilingual_invoice.png
```

## Running Tests

```bash
docker compose exec odoo odoo -d odoo18_demo --http-port=8070 --test-tags /gcc_bilingual_invoice --stop-after-init
```

## License

LGPL-3
