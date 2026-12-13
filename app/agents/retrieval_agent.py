from app.agents.log_agent import analyze_logs
from app.services.vector_store import create_vector_store


def retrieve_incidents(logs: str):

    # Step 1: Analyze application logs
    analysis = analyze_logs(logs)

    # Step 2: Extract error information
    errors = analysis["errors"]

    if not errors:
        return {
            "analysis": analysis,
            "similar_incidents": []
        }

    # Step 3: Build search query
    query = " ".join(
        f"{error['service']} {error['message']}"
        for error in errors
    )

    # Step 4: Create FAISS vector store
    vector_store = create_vector_store()

    # Step 5: Search similar incidents
    results = vector_store.similarity_search(
        query,
        k=3
    )

    # Step 6: Prepare retrieved incidents
    similar_incidents = []

    for document in results:

        similar_incidents.append({
            "incident_id": document.metadata["incident_id"],
            "service": document.metadata["service"],
            "description": document.page_content,
            "root_cause": document.metadata["root_cause"],
            "resolution": document.metadata["resolution"]
        })

    return {
        "analysis": analysis,
        "similar_incidents": similar_incidents
    }