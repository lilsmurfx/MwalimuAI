import json, argparse, faiss
from sentence_transformers import SentenceTransformer
import numpy as np
def build_index(data_path: str, index_path: str, model_name='all-MiniLM-L6-v2'):
    with open(data_path,'r',encoding='utf-8') as f:
        docs = json.load(f)
    texts = [d['text'] for d in docs]
    ids = [d['id'] for d in docs]
    model = SentenceTransformer(model_name)
    vectors = model.encode(texts, show_progress_bar=True, convert_to_numpy=True)
    dim = vectors.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(vectors)
    faiss.write_index(index, index_path)
    meta_path = index_path + '.meta.json'
    with open(meta_path,'w',encoding='utf-8') as f:
        json.dump({'ids': ids}, f)
    print('Index built:', index_path)
if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', required=True)
    parser.add_argument('--index', required=True)
    args = parser.parse_args()
    build_index(args.data, args.index)
