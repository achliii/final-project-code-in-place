import os
from openai import OpenAI

# ==========================================
# CONFIGURACIÓN DE TU API KEY DE OPENAI
# Reemplaza 'TU_API_KEY_AQUI' con tu clave real de OpenAI.
# También puedes dejarlo así y configurar la variable de entorno OPENAI_API_KEY.
# ==========================================
OPENAI_API_KEY = "TU_API_KEY_AQUI"

def call_gpt(prompt):
    # Determinar qué API key usar
    api_key = OPENAI_API_KEY
    if api_key == "TU_API_KEY_AQUI" or not api_key:
        api_key = os.getenv("OPENAI_API_KEY")

    # Si no hay API key configurada, mostramos un aviso informativo y simulamos la respuesta
    if not api_key:
        return (
            "\n[AVISO DE SIMULACIÓN LOCAL]\n"
            "El archivo 'ai.py' requiere una API Key de OpenAI para funcionar de verdad.\n"
            "Por favor, abre 'ai.py' y reemplaza 'TU_API_KEY_AQUI' por tu clave real.\n\n"
            "Prompt generado para GPT:\n"
            "-------------------------\n"
            f"{prompt}\n"
            "-------------------------\n"
        )
    
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system", 
                    "content": "Eres un asistente médico experto en hematología. Proporciona información educativa, clara y concisa sobre tipos de anemia y recomendaciones. No des diagnósticos definitivos."
                },
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error al llamar a la API de OpenAI: {str(e)}"
