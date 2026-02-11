{
    "name": "Odoo AI Assistant",
    "version": "1.1.0",
    "summary": "OCR + Image Chatbot using AI (FastAPI + RAG)",
    "description": """
    Odoo AI Assistant allows users to upload images or PDFs
    and chat with them directly from the Odoo UI.
    
    Features:
    - OCR on image/PDF upload
    - AI-powered question answering
    - FastAPI backend with RAG
    """,
    "category": "Tools",
    "author": "Ankit Mourya",
    "depends": ["base"],
    "data": [
        "views/ai_chat_view.xml",
        "views/ai_chat_menu.xml",
    ],
    "installable": True,
    "application": True,
}
