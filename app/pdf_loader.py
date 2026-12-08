
from pypdf import PdfReader


def extract_pdf_text(file_path):
    reader = PdfReader(file_path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text and text.strip():
            documents.append({
                "page": page_number,
                "text": text
            })

    return documents


if __name__ == "__main__":
    result = extract_pdf_text("data/company_policy.pdf")

    for document in result:
        print(f"Page: {document['page']}")
        print(document["text"])
