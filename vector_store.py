import numpy as np

database = []

def store_embedding(embedding, name):
    database.append({
        "vector": embedding,
        "name": name
    })

def search_embedding(query_embedding):
    results = []
    
    for item in database:
        sim = np.dot(query_embedding, item["vector"]) / (
            np.linalg.norm(query_embedding) * np.linalg.norm(item["vector"])
        )
        results.append({
            "score": sim,
            "name": item["name"]
        })
    
    results = sorted(results, key=lambda x: x["score"], reverse=True)
    return results[:3]