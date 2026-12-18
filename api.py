from benchmark_metrics import Benchmark

from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from paddleocr import PaddleOCRVL
from ci_parser import CIParser

import uuid
import os

metrics = None

app = FastAPI(title="PaddleOCR-VL 1.6 API")

pipeline = None
parser = None

# -----------------------------
# 🔹 Startup
# -----------------------------
@app.on_event("startup")
async def startup_event():
    global metrics
    metrics = Benchmark()
    global pipeline, parser

    pipeline = PaddleOCRVL(
        pipeline_version="v1.6",
        markdown_ignore_labels=None
    )

    parser = CIParser()
    metrics.loaded()

    print(f"PaddleOCR-VL: arranque completado en {metrics.load_time:.3f} segundos (modelo y parser)", flush=True)

# -----------------------------
# 🔹 Shutdown
# -----------------------------
@app.on_event("shutdown")
async def shutdown_event():
    global pipeline, parser

    if pipeline:
        pipeline = None
        print("🛑 PaddleOCRVL cerrado")

    if parser:
        parser.close()
        parser = None
        print("🛑 CIParser cerrado")

# -----------------------------
# 🔹 OCR
# -----------------------------
@app.post("/benchmark/")
@app.post("/ocr/")
async def ocr_image(file: UploadFile = File(...)):
    global pipeline, parser

    if pipeline is None or parser is None:
        return JSONResponse({"error": "Modelo no inicializado"}, status_code=500)

    temp_path = None
    try:
        # Leer archivo
        image_bytes = await file.read()
        ext = file.filename.split(".")[-1] if "." in file.filename else "jpg"
        temp_filename = f"temp_{uuid.uuid4().hex}.{ext}"

        os.makedirs("input", exist_ok=True)
        temp_path = os.path.join("input", temp_filename)

        with open(temp_path, "wb") as f:
            f.write(image_bytes)

        output, benchmark = metrics.measure(lambda: list(pipeline.predict(temp_path)))

        all_results = []
        for res in output:
            markdown_texts = res.markdown["markdown_texts"]
            parsed_texts = parser.parse(markdown_texts)

            all_results.append({
                "parsed_texts": parsed_texts,
                "markdown_texts": markdown_texts
            })

        return {"json": all_results, "benchmark": benchmark, **benchmark}

    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

    finally:
        if temp_path and os.path.exists(temp_path):
            try:
                os.remove(temp_path)
            except Exception as cleanup_error:
                print(f"⚠️ Error eliminando archivo temporal: {cleanup_error}")