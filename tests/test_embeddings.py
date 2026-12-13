from app.services.embeddings import get_embeddings

embeddings = get_embeddings()

text = "Payment Service returned HTTP 503"

vector = embeddings.embed_query(text)

print("Embedding Dimensions:", len(vector))
print("First 5 Values:", vector[:5])