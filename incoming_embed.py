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
    return embedding.get("embeddings")


