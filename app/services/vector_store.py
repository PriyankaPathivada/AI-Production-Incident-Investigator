import json

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from app.services.embeddings import get_embeddings


def create_vector_store():

    with open(
        "app/data/sample_logs/historical_incidents/incidents.json",
        "r",
        encoding="utf-8"
    ) as file:
        incidents = json.load(file)

    documents = []

    for incident in incidents:

        content = (
            f"Service: {incident['service']}\n"
            f"Error Type: {incident['error_type']}\n"
            f"Description: {incident['description']}"
        )

        document = Document(
            page_content=content,
            metadata={
                "incident_id": incident["incident_id"],
                "service": incident["service"],
                "severity": incident["severity"],
                "root_cause": incident["root_cause"],
                "resolution": incident["resolution"]
            }
        )

        documents.append(document)

    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        documents,
        embeddings
    )

    return vector_store