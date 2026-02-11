
from odoo import models, api
import base64, requests

ODOO_AI_URL = "http://host.docker.internal:8000/internal/ingest"
ODOO_API_KEY = "odoo_internal_secret"

class Attachment(models.Model):
    _inherit = "ir.attachment"

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for r in records:
            if r.datas and r.mimetype and (r.mimetype.startswith("image") or r.mimetype == "application/pdf"):
                requests.post(
                    ODOO_AI_URL,
                    headers={"x-odoo-key": ODOO_API_KEY},
                    files={"file": (r.name, base64.b64decode(r.datas))}
                )
        return records
