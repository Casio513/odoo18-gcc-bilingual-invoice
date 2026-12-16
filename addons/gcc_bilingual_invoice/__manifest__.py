{
    "name": "GCC Bilingual Tax Invoice & ZATCA Phase 1 QR",
    "version": "18.0.1.0.0",
    "category": "Accounting/Localizations",
    "summary": "English/Arabic RTL Tax Invoice PDF with ZATCA Phase 1 TLV QR code for GCC businesses",
    "description": """
GCC Bilingual Tax Invoice & ZATCA Phase 1 QR (Odoo 18.0)
========================================================
Provides a clean English/Arabic (RTL) Tax Invoice QWeb PDF report tailored for
Saudi Arabia, UAE, and GCC companies:

- Arabic customer name (`x_arabic_customer_name`) and Arabic invoice note (`x_gcc_invoice_note_ar`) on customer invoices
- Automatic ZATCA Phase 1 TLV (Tags 1-5) Base64 QR payload and embedded PNG QR code
- Bilingual English/Arabic PDF layout designed for wkhtmltopdf with proper RTL directionality
""",
    "author": "Portfolio Module",
    "license": "LGPL-3",
    "depends": ["account"],
    "data": [
        "views/account_move_views.xml",
        "report/bilingual_invoice_report.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}
