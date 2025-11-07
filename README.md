# Asistente de Redacción Académica

Este proyecto implementa un prototipo de asistente inteligente diseñado para analizar y mejorar la redacción de ensayos académicos. Utiliza la API de OpenAI para ofrecer sugerencias de estilo, coherencia y gramática basadas en ejemplos de referencia proporcionados por el usuario.

## Descripción General

El asistente permite al usuario cargar documentos en formato **PDF** o **DOCX** y obtener una versión mejorada del texto con redacción académica profesional.  
El sistema aprovecha un conjunto de ensayos previamente procesados y almacenados en un archivo `dataset.jsonl`, que actúa como referencia de estilo. Mediante aprendizaje por contexto (*in-context learning*), el modelo adapta sus respuestas para mantener consistencia con los ejemplos sin necesidad de un entrenamiento adicional (*fine-tuning*).

## Características Principales

- Lectura y procesamiento de archivos **PDF** y **DOCX**.  
- Mejora automática de redacción con base en ejemplos de referencia.  
- Descarga del ensayo mejorado en formato **.txt** o **.docx**.  
- Integración con **Streamlit** para una interfaz de usuario sencilla y funcional.  
- Uso de **OpenAI GPT-4o-mini** como modelo de lenguaje principal.  

## Requisitos del Sistema

- Python 3.9 o superior  
- Clave de API válida de OpenAI  
- Dependencias incluidas en `requirements.txt`  

## Instalación

1. Clonar este repositorio:

   ```bash
   git clone https://github.com/0liRem/IA_ENSAYOS
   cd proyecto


2. Crear y activar un entorno virtual:

python -m venv venv
venv\Scripts\activate   # En Windows
source venv/bin/activate  # En macOS o Linux


Instalar las dependencias necesarias:

pip install -r requirements.txt


Configurar las variables de entorno:

Crear un archivo .env en la raíz del proyecto con el siguiente contenido:

OPENAI_API_KEY=tu_clave_aqui

Estructura del Proyecto
📂 Proyecto/
 ├── Ensayos.py         # Aplicación principal en Streamlit
 ├── dataset.jsonl               # Ensayos de referencia (contexto de estilo)
 ├── requirements.txt            # Dependencias del proyecto
 ├── .env                        # Clave API de OpenAI (Utilizar su llave propia en el siguiente formato OPENAI_API_KEY="")
 └── README.md                   # Documentación del proyecto

Uso

Ejecutar la aplicación con el siguiente comando:

streamlit run Ensayos.py


Una vez iniciada, se abrirá una interfaz web donde el usuario podrá:

Subir un documento en formato .pdf o .docx.

Visualizar el texto extraído.

Generar una versión mejorada del ensayo según el estilo de los ejemplos del dataset.

Descargar el resultado en formato .txt o .docx.

Funcionamiento Interno

El asistente utiliza un enfoque de aprendizaje por contexto, en el cual se seleccionan aleatoriamente algunos ejemplos del archivo dataset.jsonl para definir el tono y el estilo de redacción.
Estos ejemplos se envían al modelo de lenguaje junto con el texto del usuario.
El modelo analiza el contenido y produce una versión revisada que mantiene el sentido original, pero con mayor claridad, cohesión y corrección gramatical.

Consideraciones Éticas y Académicas

Este prototipo no reemplaza la autoría ni la responsabilidad del redactor original.
Su propósito es servir como herramienta de apoyo en la revisión y mejora de textos académicos, respetando la integridad del contenido y las normas éticas de la escritura científica.