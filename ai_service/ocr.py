
import easyocr, numpy as np, cv2
from pdf2image import convert_from_bytes

reader = easyocr.Reader(['en'], gpu=False)

def ocr_image_bytes(image_bytes):
    img = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(img, cv2.IMREAD_COLOR)
    return "\n".join([r[1] for r in reader.readtext(img)])

def ocr_pdf_bytes(pdf_bytes):
    pages = convert_from_bytes(pdf_bytes)
    text = []
    for p in pages:
        img = np.array(p)
        text.extend([r[1] for r in reader.readtext(img)])
    return "\n".join(text)
