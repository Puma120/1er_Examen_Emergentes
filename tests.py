import json
import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI

from agent import crear_chain

# Cargar variables de entorno
load_dotenv()

# --------------- Modelo LLM 
# llm = ChatOllama(model="qwen2.5:3b", temperature=0)
llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", temperature=0)

# --------------- Pipeline 
chain = crear_chain(llm)

# --------------- 3 Casos obligatorios 
casos = [
    {
        "tema": "Listas de comprensión",
        "pregunta": "¿Cómo funcionan las listas de comprensión en Python y cuándo usarlas?",
        "nivel": "avanzado",
    },
    {
        "tema": "Listas de comprensión",
        "pregunta": "¿Cómo funcionan las listas de comprensión en Python y cuándo usarlas?",
        "nivel": "intermedio",
    },
    {
        "tema": "Listas de comprensión",
        "pregunta": "¿Cómo funcionan las listas de comprensión en Python y cuándo usarlas?",
        "nivel": "básico",
    },
]

# Crear carpeta outputs si no existe
os.makedirs("outputs", exist_ok=True)

# Ejecutar cada caso y guardar resultado
for i, caso in enumerate(casos, start=1):
    print(f"Caso {i}: {caso['tema']} (nivel: {caso['nivel']})")
    print(f"Pregunta: {caso['pregunta']}")

    response = chain.invoke(caso)

    # Guardar en archivo JSON
    output_path = f"outputs/out_{i}.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(response, f, indent=2, ensure_ascii=False)

    print(f"Respuesta guardada en {output_path}")
    print(json.dumps(response, indent=2, ensure_ascii=False))

print("Todos los casos ejecutados y guardados en outputs/")
