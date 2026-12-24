from fastapi import FastAPI, UploadFile, File
import google.generativeai as genai
from PIL import Image
from io import BytesIO

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Servidor activo"}


@app.post("/resol")
async def resolver(file: UploadFile = File(...), resumido: bool = Form(False), por_partes: bool = Form(False)):
    contents = await file.read()
    image = Image.open(BytesIO(contents))

    # Opcional: configurar api_key si no está en el entorno
    # genai.configure(api_key="TU_KEY")

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = (
        "Resuelve el ejercicio de la imagen."
    )
    if resumido:
        prompt += " Explica paso a paso con detalle."
    else:
        prompt += " Sé directo al grano."
    if por_partes:
        prompt += " Responde por partes."

    response = model.generate_content([prompt, image])
    return {"respuesta": response.text}