AI Code Reviewer (Python)

AI Code Reviewer es una herramienta en Python que combina análisis estático de código con retroalimentación basada en IA para evaluar la calidad de archivos Python de forma automática.

El proyecto utiliza pylint para detectar problemas de estilo y calidad, y opcionalmente integra la API de OpenAI para generar feedback tipo senior software engineer.

Características:

Análisis automático de código Python con pylint

Cálculo de score de calidad (0–10)

Clasificación de issues:

Errors

Warnings

Conventions

Refactors

Feedback inteligente generado por IA (OpenAI)

Manejo de errores y fallback cuando la API no está disponible

CLI simple y extensible

Arquitectura del Proyecto:

ai-code-reviewer/
│
├── src/
│   ├── main.py          # Punto de entrada (CLI)
│   ├── analyzer.py      # Ejecución de pylint
│   ├── scorer.py        # Extracción de score y clasificación de issues
│   ├── ai_reviewer.py   # Integración con OpenAI (IA)
│
├── example.py           # Archivo de ejemplo para análisis
├── requirements.txt
├── README.md
└── .gitignore

Requisitos:

Python 3.9+

pip

Entorno virtual recomendado (venv)

Instalación:

git clone https://github.com/PabsCueto/ai-code-reviewer.git
cd ai-code-reviewer

python -m venv venv
source venv/bin/activate   # macOS / Linux
# venv\Scripts\activate    # Windows

pip install -r requirements.txt

Ejecuta el analizador sobre cualquier archivo Python:
python src/main.py example.py

Salida esperada:

Score de calidad del código

Número de issues por categoría

Output completo de pylint

Feedback generado por IA (o fallback)

Ejemplo de Salida:
📊 Code Evaluation Summary
Score: 0.0/10

Issues detected:
- Errors: 0
- Warnings: 1
- Conventions: 3
- Refactors: 0

AI Code Review Feedback
Overall, the code requires improvements in formatting,
documentation, and indentation to meet Python best practices.

Tecnologías Utilizadas:
Python

pylint

OpenAI API

CLI (Command Line Interface)

Roadmap

Soporte para múltiples archivos

Integración con FastAPI

Exportar reportes en JSON / HTML

Tests automatizados

Dockerización

Autor:

Ing. Pablo Cueto
Ingeniería en Desarrollo de Software y Redes

Proyecto desarrollado con fines profesionales y de aprendizaje en análisis de código e inteligencia artificial.

Licencia:

Este proyecto se distribuye bajo la licencia MIT.