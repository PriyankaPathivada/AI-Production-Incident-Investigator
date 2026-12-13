# AI Production Incident Investigator

An AI-powered production incident investigation system built using
Python, FastAPI, LangGraph, RAG, FAISS, Microsoft Foundry, and PostgreSQL.

## Overview

This application helps developers investigate production failures by
analyzing application logs, retrieving similar historical incidents,
and generating evidence-based root-cause hypotheses.

## Features

- Application log upload and analysis
- Automated error and warning detection
- Historical incident retrieval using RAG
- Semantic similarity search using FAISS
- AI-powered root-cause investigation
- LangGraph workflow orchestration
- Investigation report generation
- PostgreSQL investigation history
- Streamlit dashboard
- Input validation and error handling

## Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| Backend | FastAPI |
| Frontend | Streamlit |
| AI Orchestration | LangGraph |
| LLM | Microsoft Foundry |
| Embeddings | Hugging Face |
| Vector Database | FAISS |
| Database | PostgreSQL |
| Dependency Management | uv |

## System Architecture

1. User uploads application logs through Streamlit.
2. FastAPI receives the investigation request.
3. LangGraph executes the investigation workflow.
4. Log Analysis identifies errors and warnings.
5. FAISS retrieves similar historical incidents.
6. Microsoft Foundry generates an investigation report.
7. PostgreSQL stores the investigation results.
8. Streamlit displays the findings.

## Project Structure

- `app/main.py`: FastAPI backend
- `app/agents/`: Investigation components
- `app/services/`: Log parsing, embeddings, and vector search
- `app/workflows/`: LangGraph orchestration
- `app/database/`: PostgreSQL integration
- `app/models/`: Pydantic schemas
- `app/dashboard/`: Streamlit interface
- `data/`: Synthetic incident datasets
- `tests/`: Component tests

## Installation

### 1. Clone the repository

git clone https://github.com/PriyankaPathivada/ai-production-incident-investigator.git

### 2. Navigate to the project

cd ai-production-incident-investigator

### 3. Install dependencies

uv sync

### 4. Configure environment variables

Copy `.env.example` to `.env` and provide your credentials.

### 5. Set up PostgreSQL

Create a database named `incident_db`.

The application creates the investigation reports table when the
first investigation is submitted.

### 6. Start FastAPI

uv run uvicorn app.main:app --reload

### 7. Start Streamlit

uv run streamlit run app/dashboard/streamlit_app.py

### 8. Open the application

http://localhost:8501

## Example Use Case

Question:

Why did order ORD-1025 fail?

The application:
- Identifies PaymentService HTTP 503 errors.
- Retrieves similar historical incidents.
- Generates possible root-cause explanations.
- Recommends troubleshooting actions.

## Testing

The project includes synthetic test scenarios for:

- Payment service failure
- Database connection timeout
- Inventory API timeout
- Authentication failure
- JVM memory exhaustion

## Limitations

- Root causes are hypotheses unless supported by sufficient evidence.
- Historical incident similarity does not prove causation.
- The current retrieval pipeline is designed primarily for
  investigating one incident at a time.
- The log parser supports a predefined log format.
- The application is a portfolio prototype, not a production
  incident remediation system.

## Future Improvements

- Multi-incident correlation
- OpenTelemetry tracing
- Automated evaluation metrics
- Role-based access control
- Deployment automation

## Author

Priyanka Pathivada
