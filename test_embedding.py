
import requests
def create_embedding(text):
    url = "http://localhost:11434/api/embed"
    payload = {
        "model": "nomic-embed-text:latest",
        "input": text
    }
    response = requests.post(
        url,
        json=payload,
        timeout=60
    )
    response.raise_for_status()
    embedding = response.json()["embeddings"][0]
    return embedding
