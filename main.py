import io
import os
from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Form,
)
from google import genai
from PIL import Image

app = FastAPI()


@app.post("/resolver")
async def resolver(
    file: UploadFile = File(...),
    resumido: bool = Form(False),
    por_partes: bool = Form(False),
):
  client = genai.Client(
      api_key=os.environ.get("GEMINI_API_KEY")
  )

  contents = await file.read()
  image = Image.open(io.BytesIO(contents))

  prompt = (
      "Resuelve el ejercicio de la imagen."
  )
  if resumido:
    prompt += (
        " Sé muy breve, enfocado en copiar"
        " directo al cuaderno."
    )
  else:
    prompt += " Explica paso a paso con detalle."

  if por_partes:
    prompt += (
        "\nDivide la respuesta en párrafos o"
        " líneas numeradas claras para dictar"
        " por partes."
    )

  response = client.models.generate_content(
      model="gemini-2.5-flash", contents=[image, prompt]
  )

  return {"respuesta": response.text}