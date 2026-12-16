import base64
from datetime import datetime, time, timezone

from odoo import api, fields, models


def _encode_zatca_tlv(tag, value):
    """Encode a single ZATCA Phase 1 TLV field using UTF-8 byte length."""
    text = "" if value is None else str(value).strip()
    encoded = text.encode("utf-8")
    if len(encoded) > 255:
        # Truncate cleanly on a valid UTF-8 codepoint boundary (1-byte TLV length max).
        encoded = encoded[:255].decode("utf-8", errors="ignore").encode("utf-8")
    return bytes([tag, len(encoded)]) + encoded


class ResCompany(models.Model):
    _inherit = "res.company"

    x_arabic_name = fields.Char(
        string="Company Name (Arabic)",
        help="Arabic legal name shown in the RTL supplier section of the GCC bilingual invoice.",
    )


class AccountMove(models.Model):
    _inherit = "account.move"

    x_arabic_customer_name = fields.Char(
        string="Customer Name (Arabic)",
        copy=True,
        help="Arabic customer or company name printed on the GCC bilingual tax invoice.",
    )
    x_gcc_invoice_note_ar = fields.Text(
        string="Invoice Note (Arabic)",
        copy=True,
        help="Arabic note or payment instructions printed on the GCC bilingual tax invoice.",
    )
    x_zatca_qr_str = fields.Char(
        string="ZATCA QR Base64",
        compute="_compute_zatca_qr",
        help="ZATCA Phase 1 Base64-encoded TLV payload (Tags 1-5).",
    )
    x_zatca_qr_image = fields.Binary(
        string="ZATCA QR Code",
        compute="_compute_zatca_qr",
        help="Rendered PNG QR code for the ZATCA Phase 1 TLV payload.",
    )

    def _get_zatca_timestamp_iso(self):
        self.ensure_one()
        if self.invoice_date:
            base_time = self.create_date.time() if self.create_date else time(0, 0, 0)
            dt = datetime.combine(self.invoice_date, base_time).replace(
                microsecond=0, tzinfo=timezone.utc
            )
        elif self.create_date:
            dt = self.create_date.replace(microsecond=0, tzinfo=timezone.utc)
        else:
            dt = datetime.now(timezone.utc).replace(microsecond=0)
        return dt.strftime("%Y-%m-%dT%H:%M:%SZ")

    def _build_zatca_qr_payload(self):
        self.ensure_one()
        seller_name = self.company_id.name or ""
        vat_number = self.company_id.vat or ""
        timestamp_str = self._get_zatca_timestamp_iso()
        total_with_vat = f"{abs(self.amount_total):.2f}"
        vat_total = f"{abs(self.amount_tax):.2f}"

        tlv_bytes = b"".join(
            [
                _encode_zatca_tlv(1, seller_name),
                _encode_zatca_tlv(2, vat_number),
                _encode_zatca_tlv(3, timestamp_str),
                _encode_zatca_tlv(4, total_with_vat),
                _encode_zatca_tlv(5, vat_total),
            ]
        )
        return base64.b64encode(tlv_bytes).decode("ascii")

    @api.depends(
        "move_type",
        "company_id.name",
        "company_id.vat",
        "invoice_date",
        "create_date",
        "amount_total",
        "amount_tax",
    )
    def _compute_zatca_qr(self):
        report_model = self.env["ir.actions.report"]
        for move in self:
            if move.move_type not in ("out_invoice", "out_refund") or not move.company_id:
                move.x_zatca_qr_str = False
                move.x_zatca_qr_image = False
                continue

            payload = move._build_zatca_qr_payload()
            move.x_zatca_qr_str = payload
            try:
                png_bytes = report_model.barcode(
                    "QR", payload, width=180, height=180, quiet=0
                )
                move.x_zatca_qr_image = base64.b64encode(png_bytes)
            except ValueError:
                move.x_zatca_qr_image = False
