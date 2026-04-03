import os 
import json
import numpy as np
import pandas as pd
import joblib
import requests
from sklearn.metrics.pairwise import cosine_similarity

def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model" : "nomic-embed-text",
        "input" : text_list
    })  

    embedding = r.json()
    return embedding.get("embeddings") or embedding.get("embedding")


def ask_llm(prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    })
    respone = r.json()
    return respone

incoming_query = input("Ask a Question: ")
query_emb = create_embedding([incoming_query])[0]

df = joblib.load('embeddings.joblib')

all_embed = np.vstack(df["embeddings"])
score = cosine_similarity(all_embed, [query_emb]).flatten()

top_idx = score.argsort()[::-1][:5]
top_chunks = df.iloc[top_idx]

context = top_chunks[["title", "number", "start", "end", "text"]].to_json(orient="records")

prompt = f"""
You are a helpful assistant for a web development course.

Context:
{context}

Question:
{incoming_query}

Answer clearly:
- Mention video number
- Mention timestamps
"""

answer = ask_llm(prompt)["response"]
print("\nAnswer:\n", answer)