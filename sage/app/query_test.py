from app.ingest import model, collection

def test_query(question, n_results=2):
    query_embedding =  model.encode([question]).tolist()
    results = collection.query(query_embeddings= query_embedding, n_results=n_results)
    for doc, meta in zip(results['documents'][0],results['metadatas'][0]):
        print(f"From {meta['source']}:\n{doc}\n")
        
if __name__ == "__main__":
    test_query("Who is known for being fast and scoring a lot of goals?")
