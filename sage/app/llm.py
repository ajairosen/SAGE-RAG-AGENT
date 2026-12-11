import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask(prompt):
    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[{"role":"user", "content":prompt}]
    )
    
    return response.choices[0].message.content

if __name__ == "__main__":
    answer = ask("In one sentence, What is Retrieval Augumented Generation (RAG)?")
    print(answer)