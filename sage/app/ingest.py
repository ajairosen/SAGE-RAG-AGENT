import os
import chromadb
from sentence_transformers import SentenceTransformer

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
DB_DIR = os.path.join(os.path.dirname(__file__),"..","..", "chroma_db")

model = SentenceTransformer('all-MiniLM-L6-v2')
client = chromadb.PersistentClient(path=DB_DIR)
collection = client.get_or_create_collection('sage_docs')

def load_documents():
    docs, ids = [], []
    for filename in os.listdir(DATA_DIR):
        if filename.endswith(".txt"):
            with open(os.path.join(DATA_DIR, filename), 'r', encoding='utf-8') as f:
                docs.append(f.read())
            ids.append(filename)
    return docs, ids

def ingest():
    docs,ids = load_documents()
    embeddings = model.encode(docs).tolist()
    collection.upsert(
        documents=docs,
        embeddings=embeddings,
        ids= ids,
        metadatas=[{'source':i} for i in ids],
    )
    print(f"Ingested {len(docs)} documents into Chroma")
    

if __name__ == "__main__":
    ingest()