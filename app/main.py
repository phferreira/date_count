from fastapi import FastAPI
from fastapi.responses import FileResponse
import os

app = FastAPI(title="Date Count - Contagem Regressiva")

HTML_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "index.html")


@app.get("/")
async def root():
    if os.path.exists(HTML_PATH):
        return FileResponse(HTML_PATH, media_type="text/html; charset=utf-8")
    return {"message": "Date Count API - arquivo index.html não encontrado"}
