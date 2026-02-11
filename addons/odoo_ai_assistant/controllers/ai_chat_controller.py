
from odoo import http
import requests

ODOO_AI_URL = "http://host.docker.internal:8000/internal/chat"
ODOO_API_KEY = "odoo_internal_secret"

class AIChatController(http.Controller):

    @http.route("/odoo/ai/chat", type="json", auth="user")
    def chat(self, query):
        return requests.post(
            ODOO_AI_URL,
            headers={"x-odoo-key": ODOO_API_KEY},
            json={"query": query}
        ).json()
