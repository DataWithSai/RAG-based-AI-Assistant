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

    embedding = r.json()["embeddings"]
    return embedding

jsons = os.listdir("jsons")
chunk_id = 0
my_dicts = []

for json_file in jsons:
    with open(f"jsons/{json_file}") as f:
        content = json.load(f)
        print(f"Creating Embeddings for {json_file}")
        embedings = create_embedding([c['text'] for c in content['chunks']])

    for i, chunk in enumerate(content["chunks"]):
        chunk["chunk_id"] = chunk_id
        chunk["embeddings"] = embedings[i]
        chunk_id+1
        my_dicts.append(chunk)
        
    df = pd.DataFrame.from_records(my_dicts)  
    joblib.dump(df, "embeddings.joblib")  
