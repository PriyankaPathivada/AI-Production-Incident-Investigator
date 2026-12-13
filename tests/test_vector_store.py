from app.services.vector_store import create_vector_store


vector_store = create_vector_store()

query = "PaymentService returned HTTP 503 during checkout"

results = vector_store.similarity_search(
    query,
    k=3
)

for document in results:

    print("Incident ID:", document.metadata["incident_id"])
    print("Service:", document.metadata["service"])
    print("Description:", document.page_content)
    print("Root Cause:", document.metadata["root_cause"])
    print("Resolution:", document.metadata["resolution"])
    print("-" * 50)