
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

EMBEDDING_MODEL = "gemini-embedding-001"


def generate_embedding(text, task_type="RETRIEVAL_DOCUMENT"):

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type
        )
    )

    return response.embeddings[0].values

def generate_embeddings(texts):

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=texts,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT"
        )
    )

    return [item.values for item in response.embeddings]

if __name__ == "__main__":

    text = "Employees receive 24 paid leaves per year."

    embedding = generate_embedding(text)

    print("Input text:", text)
    print("Embedding dimensions:", len(embedding))
    print("First 10 values:", embedding[:10])
