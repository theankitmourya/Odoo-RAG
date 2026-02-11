
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, UploadFile, File, Header, HTTPException
from ocr import ocr_image_bytes, ocr_pdf_bytes
from ingestion import ingest
from retrieval import retrieve
from generation import generate

ODOO_API_KEY = "odoo_internal_secret"

app = FastAPI(title="Internal AI Service", docs_url=None, redoc_url=None)

def verify(key):
    if key != ODOO_API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

@app.post("/internal/ingest")
async def ingest_from_odoo(file: UploadFile = File(...), x_odoo_key: str = Header(...)):
    verify(x_odoo_key)
    data = await file.read()
    if file.filename.lower().endswith(".pdf"):
        text = ocr_pdf_bytes(data)
    else:
        text = ocr_image_bytes(data)
    ingest(text)
    return {"status": "indexed"}

@app.post("/internal/chat")
async def chat_from_odoo(payload: dict, x_odoo_key: str = Header(...)):
    verify(x_odoo_key)
    query = payload.get("query")
    hits = retrieve(query)
    return {"answer": generate(query, hits)}
