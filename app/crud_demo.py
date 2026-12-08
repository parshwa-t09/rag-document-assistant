
import chromadb
from app.embedding_service import generate_embedding


client = chromadb.EphemeralClient()

collection = client.create_collection(
    name="crud_demo",
    embedding_function=None
)


# CREATE
text = "Employees receive 24 paid leaves per year."

collection.add(
    ids=["policy_001"],
    documents=[text],
    embeddings=[generate_embedding(text)],
    metadatas=[{"category": "leave"}]
)

print("\nCREATE:", collection.count(), "record added")


# READ
result = collection.get(ids=["policy_001"])

print("\nREAD:", result["documents"])


# UPDATE
updated_text = "Employees receive 30 paid leaves per year."

collection.update(
    ids=["policy_001"],
    documents=[updated_text],
    embeddings=[generate_embedding(updated_text)]
)

result = collection.get(ids=["policy_001"])

print("\nUPDATE:", result["documents"])


# DELETE
collection.delete(ids=["policy_001"])

print("\nDELETE: Record removed")
print("Remaining records:", collection.count())

