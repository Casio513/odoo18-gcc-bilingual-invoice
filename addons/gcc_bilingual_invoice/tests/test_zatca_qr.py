import base64
from datetime import date

from odoo.tests.common import TransactionCase, tagged


def _decode_tlv(b64_payload):
    raw = base64.b64decode(b64_payload)
    tags = {}
    idx = 0
    while idx < len(raw):
        tag = raw[idx]
        length = raw[idx + 1]
        val_bytes = raw[idx + 2 : idx + 2 + length]
        tags[tag] = val_bytes.decode("utf-8")
        idx += 2 + length
    return tags


@tagged("post_install", "-at_install")
class TestGccBilingualInvoice(TransactionCase):
    def test_zatca_tlv_utf8_and_pdf_render(self):
        company = self.env.company
        company.write({"name": "شركة الخليج للتقنية", "vat": "310122393500003"})

        partner = self.env["res.partner"].create(
            {"name": "Al-Noor Trading Co.", "vat": "300045678900003"}
        )
        income_account = self.env["account.account"].search(
            [("account_type", "=", "income"), ("company_ids", "in", company.id)],
            limit=1,
        )
        tax_15 = self.env["account.tax"].create(
            {
                "name": "Test GCC VAT 15%",
                "amount": 15.0,
                "amount_type": "percent",
                "type_tax_use": "sale",
            }
        )
        invoice = self.env["account.move"].create(
            {
                "move_type": "out_invoice",
                "partner_id": partner.id,
                "invoice_date": date(2026, 12, 16),
                "x_arabic_customer_name": "شركة النور للتجارة",
                "x_gcc_invoice_note_ar": "شكراً لتعاملكم معنا",
                "invoice_line_ids": [
                    (
                        0,
                        0,
                        {
                            "name": "Odoo 18 GCC Localization Implementation",
                            "account_id": income_account.id,
                            "quantity": 1.0,
                            "price_unit": 1000.0,
                            "tax_ids": [(6, 0, [tax_15.id])],
                        },
                    )
                ],
            }
        )
        invoice.action_post()

        self.assertTrue(invoice.x_zatca_qr_str)
        self.assertTrue(invoice.x_zatca_qr_image)

        decoded = _decode_tlv(invoice.x_zatca_qr_str)
        self.assertEqual(decoded[1], "شركة الخليج للتقنية")
        self.assertEqual(decoded[2], "310122393500003")
        self.assertTrue(decoded[3].startswith("2026-12-16T"))
        self.assertTrue(decoded[3].endswith("Z"))
        self.assertEqual(decoded[4], "1150.00")
        self.assertEqual(decoded[5], "150.00")

        html_bytes, html_fmt = self.env["ir.actions.report"]._render_qweb_html(
            "gcc_bilingual_invoice.report_bilingual_invoice", [invoice.id]
        )
        self.assertEqual(html_fmt, "html")
        html_text = html_bytes.decode("utf-8")
        self.assertIn("شركة النور للتجارة", html_text)
        self.assertIn("شكراً لتعاملكم معنا", html_text)
        self.assertIn('dir="rtl"', html_text)
        self.assertIn("data:image/png;base64,", html_text)

        report_bytes, fmt = self.env["ir.actions.report"]._render_qweb_pdf(
            "gcc_bilingual_invoice.report_bilingual_invoice", [invoice.id]
        )
        self.assertIn(fmt, ("pdf", "html"))
        self.assertTrue(report_bytes)
