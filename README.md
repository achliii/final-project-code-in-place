# 🩸 Diagnosticador de Hemogramas (Anemia Assistant)

Este es el proyecto final desarrollado para el curso **Code in Place 2026 (CS 106A)** de la **Universidad de Stanford**. El proyecto es una herramienta interactiva por consola (CLI) diseñada para ayudar a interpretar los valores clave de un hemograma (cuadro hemático) y estimar posibles tipos de anemia utilizando Inteligencia Artificial (GPT).

---

## 🔗 Despliegue y Demo
El proyecto está publicado y se puede ejecutar directamente en el entorno web oficial de Stanford Code in Place:
👉 **[Ejecutar en Stanford Code in Place](https://codeinplace.stanford.edu/cip6/share/sjUou74wrZfmd3ejuVDg)**

---

## 📋 Características

- **Soporte Bilingüe:** Interfaz y diagnóstico disponibles en **Español** e **Inglés**.
- **Análisis Inteligente:** Utiliza GPT para procesar los datos ingresados y proporcionar un diagnóstico resumido junto con recomendaciones de salud.
- **Interfaz Amigable por Consola:** Formateada con bordes de caracteres y flujos paso a paso limpios.
- **Enfoque Clínico:** Solicita índices eritrocitarios esenciales para un análisis diferencial inicial de anemias.

---

## 🔬 Parámetros de Laboratorio Analizados

El sistema solicita los siguientes valores del hemograma para construir la consulta médica de orientación:

| Parámetro | Nombre en Inglés | Descripción Clínica |
| :--- | :--- | :--- |
| **Hemoglobina** | Hemoglobin | Proteína en los glóbulos rojos que transporta oxígeno. Su disminución define la presencia de anemia. |
| **VCM** (Volumen Corpuscular Medio) | MCV | Mide el tamaño promedio de los glóbulos rojos (ayuda a clasificar en microcítica, normocítica o macrocítica). |
| **HCM** (Hemoglobina Corpuscular Media) | MCH | Cantidad promedio de hemoglobina por glóbulo rojo (ayuda a clasificar en hipocrómica o normocrómica). |
| **RDW%** (Amplitud de Distribución Eritrocitaria) | RDW% | Mide la variación en el tamaño de los glóbulos rojos (anisocitosis). Crucial para diferenciar anemias ferropénicas. |

---

## 🛠️ Estructura del Proyecto

El repositorio cuenta con la siguiente estructura:

- `main.py`: Código principal del programa. Maneja la interacción con el usuario, la traducción de los prompts y la llamada al modelo de IA.
- `README.md`: Documentación del proyecto (este archivo).

---

## 🚀 Ejecución

### 1. Ejecución en Code in Place (Recomendado)
Para probarlo de inmediato sin configuraciones locales, haz clic en el siguiente enlace:
[https://codeinplace.stanford.edu/cip6/share/sjUou74wrZfmd3ejuVDg](https://codeinplace.stanford.edu/cip6/share/sjUou74wrZfmd3ejuVDg) y presiona el botón **Run**.

---

### 2. Ejecución Local (Python 3)
El programa utiliza el módulo `ai` provisto internamente por la plataforma de Stanford para interactuar con GPT. Si deseas ejecutarlo de forma local, debes simular o proveer tu propio archivo `ai.py` con una API Key.

#### Paso A: Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/final-project-code-in-place.git
cd final-project-code-in-place
```

#### Paso B: Crear un archivo `ai.py` local
Crea un archivo llamado `ai.py` en el mismo directorio. Puedes usar este código de ejemplo que utiliza la biblioteca oficial de OpenAI o usar una respuesta de prueba:

```python
# Ejemplo de ai.py utilizando OpenAI
import os
from openai import OpenAI

def call_gpt(prompt):
    # Asegúrate de tener tu API Key configurada como variable de entorno: OPENAI_API_KEY
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return (
            "[MODO SIMULACIÓN LOCAL]\n"
            "No se detectó la variable de entorno OPENAI_API_KEY.\n"
            f"El prompt que se enviaría a GPT es:\n{prompt}"
        )
    
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Eres un asistente médico experto en hematología. Proporciona información educativa, no diagnósticos definitivos."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error al llamar a la API de OpenAI: {str(e)}"
```

#### Paso C: Instalar dependencias necesarias
Si usas la integración con OpenAI:
```bash
pip install openai
```

#### Paso D: Correr la aplicación
```bash
python main.py
```

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)
Este software es una herramienta con fines puramente educativos e informativos creada como parte de un curso académico. **No sustituye el diagnóstico, consejo o tratamiento médico profesional.** Siempre consulte a un médico o profesional de la salud calificado para interpretar los resultados de cualquier examen de laboratorio.

---

## 🎓 Sobre el Curso
- **Curso:** CS 106A - Code in Place (Stanford University)
- **Edición:** 2026 (cip6)
- **Instructorado/Mentoría:** Comunidad global de Stanford
