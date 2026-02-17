from pydantic import BaseModel, Field


class TutorRespuesta(BaseModel):
    """Schema para la respuesta del tutor de programación en Python."""

    tema: str = Field(
        description="Tema de programación en Python sobre el cual se responde"
    )
    nivel: str = Field(
        description="Nivel del estudiante: 'básico', 'intermedio' o 'avanzado'"
    )
    respuesta_breve: str = Field(
        description="Explicación breve y clara del tema consultado"
    )
    ejemplo_codigo: str = Field(
        description="Ejemplo de código Python ilustrativo del tema, dentro de un string"
    )
    errores_comunes: list[str] = Field(
        description="Lista de errores comunes que se cometen al trabajar con este tema"
    )
    quiz: list[str] = Field(
        description="Mini-quiz de exactamente 2 preguntas sobre el tema para evaluar comprensión"
    )
