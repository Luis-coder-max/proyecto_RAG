import chromadb

from src.config import CHROMA_DIR, COLLECTION_NAME


client = chromadb.PersistentClient(path=str(CHROMA_DIR))
collection = client.get_or_create_collection(COLLECTION_NAME)

print(f"Fragmentos guardados: {collection.count()}")

if collection.count() > 0:
    result = collection.peek(limit=3)
    for index, document in enumerate(result.get("documents", []), start=1):
        print()
        print(f"Fragmento {index}:")
        print(document[:500])

