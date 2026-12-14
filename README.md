# AI Production Incident Investigator

An AI-powered production incident investigation system built using
Python, FastAPI, LangGraph, RAG, FAISS, Microsoft Foundry, and PostgreSQL.

## Overview

This application helps developers investigate production failures by
analyzing application logs, retrieving similar historical incidents,
and generating evidence-based root-cause hypotheses.

## Live Demo

The AI Production Incident Investigator is deployed
and accessible through a public Streamlit application.

### Application

[Launch AI Incident Investigator](https://genai-incident-investigator.streamlit.app/)

### Backend API

[FastAPI Swagger Documentation](https://ai-production-incident-investigator-376e.onrender.com/docs)

### Source Code

[GitHub Repository](https://github.com/PriyankaPathivada/ai-production-incident-investigator)

### Demo Instructions

1. Open the Streamlit application.
2. Upload a sample production log file.
3. Enter an investigation question.
4. Click Investigate.
5. Review log analysis, similar incidents, and the AI report.

Example question:

Why did order ORD-1025 fail?

Note: The backend uses Render's free hosting tier,
so the first request after inactivity may take longer.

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
| Programming Language | Python |
| Backend API | FastAPI |
| Frontend | Streamlit |
| AI Workflow Orchestration | LangGraph |
| LLM | Microsoft Foundry (gpt-4.1-mini) |
| Embedding Model | Microsoft Foundry (text-embedding-3-small) |
| Retrieval Architecture | Retrieval-Augmented Generation (RAG) |
| Vector Search | FAISS |
| Database | PostgreSQL (Supabase) |
| Backend Hosting | Render |
| Frontend Hosting | Streamlit Community Cloud |
| Dependency Management | uv |
| Version Control | Git and GitHub |

## System Architecture

User
  |
  v
Streamlit Community Cloud
  |
  v
FastAPI Backend (Render)
  |
  v
LangGraph Investigation Workflow
  |
  +--> Log Parsing and Error Analysis
  |
  +--> Historical Incident Retrieval
  |       |
  |       +--> Microsoft Foundry Embeddings
  |       +--> FAISS Similarity Search
  |
  +--> Root Cause Investigation
          |
          +--> Microsoft Foundry (gpt-4.1-mini)
  |
  v
Investigation Report
  |
  +--> Supabase PostgreSQL
  |
  v
Streamlit Dashboard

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
## Deployment

The application is deployed without Docker.

### Backend

FastAPI is hosted on Render using Python and Uvicorn.

### Frontend

Streamlit is hosted on Streamlit Community Cloud.

### Database

Supabase provides hosted PostgreSQL for storing
investigation reports.

### AI Services

Microsoft Foundry provides:

- gpt-4.1-mini for investigation report generation.
- text-embedding-3-small for semantic embeddings.

### Configuration

API keys and database credentials are stored in
environment variables rather than committed to GitHub.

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
