import chromadb

from src.config import (
    CHROMA_DIR,
    COLLECTION_NAME,
    EMBEDDING_MODEL,
    LLM_MODEL,
)
from src.ollama_client import generate_answer, get_embedding


def answer_question(question: str, similarity_top_k: int = 4) -> dict:
    chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = chroma_client.get_or_create_collection(COLLECTION_NAME)

    if collection.count() == 0:
        return {
            "answer": "",
            "sources": [],
            "error": "El índice está vacío. Ejecuta primero python -m src.index_documents.",
        }

    question_embedding = get_embedding(EMBEDDING_MODEL, question)
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=similarity_top_k,
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    if not documents:
        return {
            "answer": "",
            "sources": [],
            "error": "No se recuperaron fragmentos para la pregunta.",
        }

    context = "\n\n".join(
        f"Fragmento {index + 1}:\n{document}"
        for index, document in enumerate(documents)
    )
    prompt = f"""
Responde en español usando solo el contexto proporcionado.
Si la respuesta no aparece en el contexto, di que no hay información suficiente.

Contexto:
{context}

Pregunta:
{question}

Respuesta:
""".strip()

    answer = generate_answer(LLM_MODEL, prompt)

    sources = [
        {
            "text": document,
            "metadata": metadata or {},
        }
        for document, metadata in zip(documents, metadatas)
    ]

    return {
        "answer": answer,
        "sources": sources,
        "error": "",
    }
