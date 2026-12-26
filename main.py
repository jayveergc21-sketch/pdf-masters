from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader, PdfWriter
from io import BytesIO
from typing import List

app = FastAPI(title="PDF MASTERS API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
def health():
    return {"status": "ok", "service": "PDF MASTERS"}

@app.post("/merge")
async def merge_pdfs(files: List[UploadFile] = File(...)):
    if len(files) < 2:
        raise HTTPException(400, "Upload at least two PDF files")
    writer = PdfWriter()
    for f in files:
        if not f.filename.lower().endswith(".pdf"):
            raise HTTPException(400, "Only PDF files are accepted")
        reader = PdfReader(BytesIO(await f.read()))
        for page in reader.pages:
            writer.add_page(page)
    out = BytesIO()
    writer.write(out)
    from fastapi.responses import StreamingResponse
    out.seek(0)
    return StreamingResponse(out, media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="merged.pdf"'})

@app.post("/split")
async def split_pdf(file: UploadFile = File(...), start_page: int = 1, end_page: int = 1):
    reader = PdfReader(BytesIO(await file.read()))
    if start_page < 1 or end_page < start_page or end_page > len(reader.pages):
        raise HTTPException(400, "Invalid page range")
    writer = PdfWriter()
    for i in range(start_page - 1, end_page):
        writer.add_page(reader.pages[i])
    out = BytesIO()
    writer.write(out)
    from fastapi.responses import StreamingResponse
    out.seek(0)
    return StreamingResponse(out, media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="split.pdf"'})

@app.post("/extract-text")
async def extract_text(file: UploadFile = File(...)):
    reader = PdfReader(BytesIO(await file.read()))
    return {"text": "\n".join(page.extract_text() or "" for page in reader.pages)}
