
from pathlib import Path

DOCUMENTS_DIR = Path(__file__).parent.parent / "documents"


def document_loader():
    documents = []

    
    for file in DOCUMENTS_DIR.glob("*.md"):
        content = file.read_text(encoding="utf-8")

        
        documents.append({
            "document": file.name,
            "content": content
        })

    return documents



if __name__ == "__main__":
    documents = document_loader()

    print(f"Loaded all {len(documents)} documents")

    for document in documents:
        print(document["document"])
