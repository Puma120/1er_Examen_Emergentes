from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

from schemas import TutorRespuesta

# --------------- Parser 
json_parser = JsonOutputParser(pydantic_object=TutorRespuesta)

# Obtenemos las instrucciones de formato generadas a partir del schema
format_instructions = json_parser.get_format_instructions()

# --------------- Prompt 
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Eres un tutor experto en programación en Python. "
        "Tu tarea es ayudar a estudiantes respondiendo preguntas sobre Python. "
        "Responde ÚNICAMENTE con un JSON válido, sin texto adicional fuera del JSON. "
        "Asegúrate de que el campo 'quiz' contenga exactamente 2 preguntas. "
        "El campo 'ejemplo_codigo' debe contener código Python válido. "
        "\n\n{format_instructions}"
    ),
    (
        "human",
        "Tema: {tema}\nPregunta: {pregunta}\nNivel: {nivel}"
    )
])


def crear_chain(llm):
    """Crea y retorna el pipeline LCEL: prompt | llm | parser."""
    chain = prompt.partial(
        format_instructions=format_instructions
    ) | llm | json_parser
    return chain
