import json
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

from agent import crear_chain

# Cargar variables de entorno (.env)
load_dotenv()

# --------------- Modelo LLM 
# Usamos Ollama con el modelo local qwen2.5:3b
# Para usar Google Gemini, descomenta las líneas siguientes y comenta la de Ollama:
#   from langchain_google_genai import ChatGoogleGenerativeAI
#   llm = ChatGoogleGenerativeAI(model="gemini-3-flash", temperature=0)
llm = ChatOllama(model="qwen2.5:3b", temperature=0)

# --------------- Pipeline LCEL 
chain = crear_chain(llm)

# --------------- Caso de prueba 
caso_prueba = {
    "tema": "Listas en Python",
    "pregunta": "¿Cómo puedo agregar elementos a una lista en Python?",
    "nivel": "básico",
}

print("TUTOR DE PROGRAMACIÓN EN PYTHON")
print(f"Tema:     {caso_prueba['tema']}")
print(f"Pregunta: {caso_prueba['pregunta']}")
print(f"Nivel:    {caso_prueba['nivel']}")

# Ejecutar el chain
response = chain.invoke(caso_prueba)

# Imprimir el objeto parseado
print("\n--- Respuesta parseada ---")
print(json.dumps(response, indent=2, ensure_ascii=False))

# Imprimir el tipo de la respuesta
print(f"\ntype(response) = {type(response)}")

