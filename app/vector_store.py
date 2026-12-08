
import chromadb
from pathlib import Path
from app.document_processor import process_document


client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_or_create_collection(
    name="company_policies",
    embedding_function=None,
    configuration={
        "hnsw": {
            "space": "cosine"
        }
    }
)


def store_document(file_path):

    chunks = process_document(file_path)

    file_name = Path(file_path).name

    ids = [
        f"{file_name}_{chunk['chunk_id']}"
        for chunk in chunks
    ]

    documents = [
        chunk["text"] for chunk in chunks
    ]

    embeddings = [
        chunk["embedding"] for chunk in chunks
    ]

    metadatas = [
        {
            "source": file_name,
            "page": chunk["page"],
            "chunk_id": chunk["chunk_id"]
        }
        for chunk in chunks
    ]

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(chunks)


if __name__ == "__main__":

    total = store_document(
        "data/company_policy.pdf"
    )

    print("Processed chunks:", total)
    print("Collection name:", collection.name)
    print("Total stored records:", collection.count())
    print("Database location: chroma_db/")
    print("Document stored successfully!")
