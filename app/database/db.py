import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()
import json


def save_investigation(result):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO investigation_reports (
            question,
            total_logs,
            error_count,
            warning_count,
            affected_services,
            similar_incidents,
            report
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING id
    """, (
        result["question"],
        result["total_logs"],
        result["error_count"],
        result["warning_count"],
        ", ".join(result["affected_services"]),
        json.dumps(result["similar_incidents"]),
        result["report"]
    ))

    investigation_id = cursor.fetchone()[0]

    connection.commit()

    cursor.close()
    connection.close()

    return investigation_id

def get_connection():
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode=os.getenv("DB_SSLMODE", "prefer")
    )

    return connection


def create_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id SERIAL PRIMARY KEY,
            question TEXT NOT NULL,
            total_logs INTEGER,
            error_count INTEGER,
            warning_count INTEGER,
            affected_services TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()

    cursor.close()
    connection.close()


def save_incident(question, analysis):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO incidents (
            question,
            total_logs,
            error_count,
            warning_count,
            affected_services
        )
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id
    """, (
        question,
        analysis["total_logs"],
        analysis["error_count"],
        analysis["warning_count"],
        ", ".join(analysis["affected_services"])
    ))

    incident_id = cursor.fetchone()[0]

    connection.commit()

    cursor.close()
    connection.close()

    return incident_id

def create_investigation_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS investigation_reports (
            id SERIAL PRIMARY KEY,
            question TEXT NOT NULL,
            total_logs INTEGER,
            error_count INTEGER,
            warning_count INTEGER,
            affected_services TEXT,
            similar_incidents JSONB,
            report TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()

    cursor.close()
    connection.close()


def get_incidents():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM incidents
        ORDER BY created_at DESC, id DESC
    """)

    incidents = cursor.fetchall()

    cursor.close()
    connection.close()

    return incidents