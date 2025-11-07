import os
import json
from PyPDF2 import PdfReader
from dotenv import load_dotenv
from openai import OpenAI

# Cargar clave de API desde .env
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Carpeta donde están los ensayos PDF
PDF_FOLDER = "ensayos"
OUTPUT_FILE = "dataset.jsonl"

def extraer_texto_pdf(ruta_pdf):
    """Extrae texto de un archivo PDF."""
    texto = ""
    try:
        lector = PdfReader(ruta_pdf)
        for pagina in lector.pages:
            texto += pagina.extract_text() + "\n"
    except Exception as e:
        print(f"Error al leer {ruta_pdf}: {e}")
    return texto.strip()

def mejorar_texto(texto):
    """Genera una versión mejorada del texto usando GPT."""
    try:
        respuesta = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Eres un experto en redacción académica. Mejora el estilo, gramática y coherencia del texto sin alterar su contenido."},
                {"role": "user", "content": texto}
            ]
        )
        return respuesta.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error al mejorar texto: {e}")
        return None

def generar_dataset():
    """Crea un archivo JSONL con pares de ensayo original y mejorado."""
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f_out:
        for archivo in os.listdir(PDF_FOLDER):
            if archivo.endswith(".pdf"):
                ruta = os.path.join(PDF_FOLDER, archivo)
                print(f"📘 Procesando: {archivo}")

                texto_original = extraer_texto_pdf(ruta)
                if len(texto_original) < 100:
                    print(" Texto demasiado corto, saltando.")
                    continue

                texto_mejorado = mejorar_texto(texto_original)
                if texto_mejorado:
                    entrada = {
                        "messages": [
                            {"role": "user", "content": texto_original},
                            {"role": "assistant", "content": texto_mejorado}
                        ]
                    }
                    f_out.write(json.dumps(entrada, ensure_ascii=False) + "\n")
                    print("Guardado en dataset.jsonl")
                else:
                    print("No se pudo mejorar el texto.")
    print("\n Dataset generado con éxito:", OUTPUT_FILE)

if __name__ == "__main__":
    generar_dataset()
