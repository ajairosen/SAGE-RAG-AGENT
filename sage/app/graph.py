from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from app.ingest import model, collection
from app.llm import ask as generate_answer

class GraphState(TypedDict):
    question:str
    context:str
    sources: List[str]
    answer:str
    
def retrieve_node(state: GraphState) -> GraphState:
    query_embedding = model.encode([state['question']]).tolist()
    results = collection.query(query_embeddings=query_embedding, n_results=2)
    sources = [meta['source'] for meta in results['metadatas'][0]]
    context = "\n\n".join(results['documents'][0])
    return {**state, 'context':context, 'sources':sources}

def generate_node(state: GraphState) -> GraphState:
    prompt = f"""
    Answer the questio using only the context below.
    If the answer isn't in the context say you don't know
    
    Context:
    {state['context']}
    
    Question: {state['question']}
    """
    answer = generate_answer(prompt)
    return {**state, "answer":answer}

builder = StateGraph(GraphState)
builder.add_node("retrieve", retrieve_node)
builder.add_node("generate", generate_node)
builder.set_entry_point('retrieve')
builder.add_edge("retrieve", "generate")
builder.add_edge("generate", END)

rag_graph = builder.compile()