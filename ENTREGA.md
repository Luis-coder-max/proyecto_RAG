# Checklist de entrega

## Entregables pedidos

- Repositorio Git con el código organizado.
- Fichero `requirements.txt` con las dependencias.
- `README.md` con instalación y ejecución.
- Memoria breve en `memoria.md`.
- Aplicación funcional con interfaz web en Streamlit.
- Documentos de prueba dentro de `data/`.

## Comandos para demostrar funcionamiento

```powershell
python -m src.index_documents
python check_index.py
streamlit run app.py
```

## Modelos usados

- Modelo generativo: `llama3.2`
- Modelo de embeddings: `nomic-embed-text`

## Carpetas importantes

- `data/`: documentos usados por el RAG.
- `src/`: código principal.
- `storage/chroma/`: base vectorial generada automáticamente.

