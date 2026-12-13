import os
from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from tavily import TavilyClient
from app.ingest import model, collection
from app.llm import ask as generate_answer

tavily_client = TavilyClient(api_key=os.environ.get("TAVILY_API_KEY"))

class GraphState(TypedDict):
    question:str
    route:str
    context:str
    sources: List[str]
    answer:str
    
def classify_node(state: GraphState) -> GraphState:
    prompt = f"""You decide how to answer the question.
    There are two sources available
    - LOCAL: a small database containing only biographies of three footballers: Messi, Ronaldo, and Neymar
    - WEB: Live web search, for anything current, or anything not about those three players careers
    
    Reply with exacty one word, LOCAL or WEB, for this question:
    {state['question']}"""
    decision = generate_answer(prompt=prompt).strip().upper()
    route = "web" if "WEB" in decision else "local"
    return {**state, "route": route}
    
    
def retrieve_node(state: GraphState) -> GraphState:
    query_embedding = model.encode([state['question']]).tolist()
    results = collection.query(query_embeddings=query_embedding, n_results=2)
    sources = [meta['source'] for meta in results['metadatas'][0]]
    context = "\n\n".join(results['documents'][0])
    return {**state, 'context':context, 'sources':sources}


def web_search_node(state:GraphState) -> GraphState:
    response = tavily_client.search(state['question'], max_results=3)
    snippets = [r['content'] for r in response['results']]
    sources = [r['url'] for r in response['results']]
    context = "\n\n".join(snippets)
    return {**state, "context":context, "sources":sources}


def generate_node(state: GraphState) -> GraphState:
    prompt = f"""
    Answer the question using only the context below.
    If the answer isn't in the context say you don't know
    
    Context:
    {state['context']}
    
    Question: {state['question']}
    """
    answer = generate_answer(prompt)
    return {**state, "answer":answer}


def route_decision(state: GraphState) -> str:
    return state['route']


builder = StateGraph(GraphState)
builder.add_node("classify", classify_node)
builder.add_node("retrieve", retrieve_node)
builder.add_node("web_search", web_search_node)
builder.add_node("generate", generate_node)


builder.set_entry_point('classify')
builder.add_conditional_edges('classify', route_decision, {"local": 'retrieve', 'web':'web_search'})
builder.add_edge("retrieve", "generate")
builder.add_edge('web_search', 'generate')
builder.add_edge("generate", END)

rag_graph = builder.compile()