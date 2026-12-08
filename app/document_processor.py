
from app.pdf_loader import extract_pdf_text
from app.text_chunker import create_chunks
from app.embedding_service import generate_embeddings


def process_document(file_path):

    documents = extract_pdf_text(file_path)

    chunks = create_chunks(documents)

    texts = [chunk["text"] for chunk in chunks]

    embeddings = generate_embeddings(texts)

    if len(chunks) != len(embeddings):
        raise ValueError("Embedding count mismatch")

    for chunk, embedding in zip(chunks, embeddings):
        chunk["embedding"] = embedding

    return chunks


if __name__ == "__main__":

    results = process_document("data/company_policy.pdf")

    print("Total chunks:", len(results))
    print("Total embeddings:", len(results))
    print("Embedding dimensions:", len(results[0]["embedding"]))

    print("\nFirst chunk ID:", results[0]["chunk_id"])
    print("First chunk page:", results[0]["page"])
    print("First 10 values:", results[0]["embedding"][:10])
