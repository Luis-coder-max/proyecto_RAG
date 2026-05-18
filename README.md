# Sistema RAG local con Ollama, ChromaDB y Streamlit

Este proyecto implementa un sistema de pregunta-respuesta local usando RAG
`Retrieval-Augmented Generation`. La aplicacion permite cargar documentos
propios, indexarlos en una base vectorial y hacer preguntas sobre su contenido
sin usar APIs externas de pago.

## Requisitos

- Windows 10/11
- Python 3.10 o superior
- Ollama instalado y abierto
- Al menos 8 GB de RAM

## Instalacion

Desde PowerShell o Git Bash, entra en la carpeta del proyecto:

```bash
cd "C:/Users/lgmon/Documents/Codex/2026-05-18/files-mentioned-by-the-user-proyecto"
```

Descarga los modelos de Ollama:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

Crea y activa el entorno virtual.

En PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

En Git Bash:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Anadir documentos

Los documentos se colocan en la carpeta `data/`.

Formatos admitidos:

- `.txt`
- `.md`
- `.pdf`
- `.docx`

El proyecto ya incluye varios documentos de prueba sobre RAG, embeddings,
Ollama, ChromaDB y limitaciones del sistema.

## Indexar documentos

Antes de usar la interfaz hay que crear el indice vectorial:

```bash
python -m src.index_documents
```

El script lee los documentos de `data/`, los divide en fragmentos, genera
embeddings con `nomic-embed-text` mediante Ollama y los guarda en ChromaDB.

Para comprobar que el indice contiene fragmentos:

```bash
python check_index.py
```

## Ejecutar la interfaz

```bash
streamlit run app.py
```

Despues abre la direccion que muestre Streamlit, normalmente:

```text
http://localhost:8501
```

## Preguntas de prueba

Puedes probar con:

- Que es RAG y que problema resuelve?
- Que es un embedding?
- Que papel tiene ChromaDB?
- Por que Ollama permite ejecutar el sistema en local?
- Que limitaciones tiene este proyecto?

## Estructura

```text
.
├── app.py
├── check_index.py
├── requirements.txt
├── memoria.md
├── setup_proyecto.ps1
├── data/
├── storage/
└── src/
    ├── config.py
    ├── document_loader.py
    ├── index_documents.py
    ├── ollama_client.py
    └── rag_engine.py
```

## Componentes

- `Ollama`: ejecuta el modelo generativo y el modelo de embeddings en local.
- `nomic-embed-text`: convierte fragmentos y preguntas en vectores.
- `ChromaDB`: almacena los vectores y permite busqueda por similitud semantica.
- `Streamlit`: ofrece una interfaz web sencilla.
- `Python`: coordina la carga de documentos, la indexacion y las consultas.

## Funcionamiento

Cuando el usuario hace una pregunta, el sistema la convierte en un embedding y
busca en ChromaDB los fragmentos mas parecidos. Despues construye un prompt con
esos fragmentos y pide a Ollama que genere una respuesta en espanol usando solo
el contexto recuperado.

