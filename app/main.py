## to run the server -http://127.0.0.1:8000/docs to fetch endpoints 
##

import logging

from fastapi import FastAPI, HTTPException

from app.models.schemas import IncidentRequest, IncidentResponse
from app.workflows.investigation_graph import create_investigation_graph
from app.database.db import create_investigation_table, save_investigation
from app.services.log_parser import parse_logs


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI Production Incident Investigator")

graph = create_investigation_graph()


@app.get("/")
def home():
    return {"message": "AI Incident Investigator API is running"}


@app.post("/investigate", response_model=IncidentResponse)
def investigate(request: IncidentRequest):

    # Validate question and logs
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Investigation question cannot be empty."
        )

    if not request.logs.strip():
        raise HTTPException(
            status_code=400,
            detail="Log file cannot be empty."
        )

    # Validate supported log format
    parsed_logs = parse_logs(request.logs)

    if not parsed_logs:
        raise HTTPException(
            status_code=400,
            detail="No valid log entries found. Check the log format."
        )

    try:
        # Run existing LangGraph workflow
        result = graph.invoke({
            "logs": request.logs,
            "question": request.question,
            "analysis": {},
            "similar_incidents": [],
            "report": ""
        })

        analysis = result["analysis"]

        investigation_result = IncidentResponse(
            question=request.question,
            total_logs=analysis["total_logs"],
            error_count=analysis["error_count"],
            warning_count=analysis["warning_count"],
            affected_services=analysis["affected_services"],
            similar_incidents=result["similar_incidents"],
            report=result["report"]
        )

        # Save investigation to PostgreSQL
        create_investigation_table()

        investigation_id = save_investigation(
            investigation_result.model_dump()
        )

        logger.info(
            "Investigation saved successfully with ID: %s",
            investigation_id
        )

        return investigation_result

    except Exception:
        logger.exception("Investigation processing failed")

        raise HTTPException(
            status_code=500,
            detail="Investigation failed. Check backend logs for details."
        )