import os, json
from .embeddings import Embedder
import faiss, openai
def load_index(index_path):
    index = faiss.read_index(index_path)
    with open(index_path + '.meta.json','r',encoding='utf-8') as f:
        meta = json.load(f)
    return index, meta['ids']

def retrieve(index, ids_map, query, embedder:Embedder, top_k=3):
    qv = embedder.encode(query)
    D, I = index.search(qv, top_k)
    results = []
    for idx in I[0]:
        if idx < len(ids_map):
            results.append(ids_map[idx])
    return results

def call_openai(prompt, max_tokens=400, temperature=0.2):
    key = os.getenv('OPENAI_API_KEY')
    if not key:
        return {'error':'OPENAI_API_KEY not set', 'sample':'Set OPENAI_API_KEY env var to get real outputs'}
    openai.api_key = key
    resp = openai.Completion.create(engine='text-davinci-003', prompt=prompt, max_tokens=max_tokens, temperature=temperature)
    return {'text': resp.choices[0].text.strip()}
