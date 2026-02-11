from odoo import models, fields
import base64, requests

class AIChat(models.Model):
    _name = "ai.chat"
    _description = "AI Image Chat"

    image = fields.Binary(string="Upload Image / PDF", required=True)
    filename = fields.Char(string="File Name")
    question = fields.Text(string="Your Question", required=True)
    answer = fields.Text(string="AI Answer", readonly=True)

    def action_ask_ai(self):
        for rec in self:
            file_bytes = base64.b64decode(rec.image)

            response = requests.post(
                "http://host.docker.internal:8000/internal/ingest",
                headers={"x-odoo-key": "odoo_internal_secret"},
                files={"file": (rec.filename or "upload", file_bytes)},
                timeout=60
            )

            response = requests.post(
                "http://host.docker.internal:8000/internal/chat",
                headers={"x-odoo-key": "odoo_internal_secret"},
                json={"query": rec.question},
                timeout=60
            )

            rec.answer = response.json().get("answer", "No answer returned")
