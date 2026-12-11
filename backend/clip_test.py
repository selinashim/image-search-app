from fastembed import TextEmbedding, ImageEmbedding
import numpy as np

text_model = TextEmbedding("Qdrant/clip-ViT-B-32-text")
vec = list(text_model.embed(["a dog on the beach"]))[0]
print(len(vec), np.linalg.norm(vec))