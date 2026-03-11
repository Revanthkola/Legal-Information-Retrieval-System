from sentence_transformers import SentenceTransformer, util
import torch
from dataset_loader import load_dataset

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load dataset
sections, offenses, descriptions, punishments = load_dataset()

# Build corpus
corpus = [o + " " + d for o, d in zip(offenses, descriptions)]

# Create embeddings once
embeddings = model.encode(corpus, convert_to_tensor=True)


def search_ipc(query):

    query_embedding = model.encode(query, convert_to_tensor=True)

    scores = util.cos_sim(query_embedding, embeddings)

    best_score = float(scores.max())
    best_index = int(scores.argmax())

    # Reject unrelated questions
    if best_score < 0.40:
        return None

    result = {
        "section": sections[best_index],
        "offense": offenses[best_index],
        "description": descriptions[best_index].split("\n")[0],
        "punishment": punishments[best_index]
    }

    return result