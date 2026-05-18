import chromadb

from src.config import (
    CHROMA_DIR,
    COLLECTION_NAME,
    DATA_DIR,
    EMBEDDING_MODEL,
)
from src.document_loader import load_documents, split_into_chunks
from src.ollama_client import get_embedding


def index_documents() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)

    documents = load_documents(DATA_DIR)
    if not documents:
        raise RuntimeError(
            f"No hay documentos en {DATA_DIR}. Añade archivos antes de indexar."
        )

    chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    try:
        chroma_client.delete_collection(COLLECTION_NAME)
    except ValueError:
        pass

    collection = chroma_client.get_or_create_collection(COLLECTION_NAME)

    ids = []
    texts = []
    metadatas = []
    embeddings = []

    for document_index, document in enumerate(documents, start=1):
        chunks = split_into_chunks(document["text"])
        print(
            f"Documento {document_index}/{len(documents)}: "
            f"{document['metadata']['file_name']} -> {len(chunks)} fragmentos"
        )

        for chunk_index, chunk in enumerate(chunks, start=1):
            ids.append(f"doc-{document_index}-chunk-{chunk_index}")
            texts.append(chunk)
            metadatas.append(
                {
                    **document["metadata"],
                    "chunk": chunk_index,
                }
            )
            embeddings.append(get_embedding(EMBEDDING_MODEL, chunk))

    collection.add(
        ids=ids,
        documents=texts,
        metadatas=metadatas,
        embeddings=embeddings,
    )

    print(f"Indexados {len(documents)} documento(s).")
    print(f"Fragmentos guardados: {collection.count()}")
    print(f"Base vectorial: {CHROMA_DIR}")


if __name__ == "__main__":
    index_documents()
