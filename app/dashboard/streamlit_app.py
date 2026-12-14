##Step 1: This file is about the complete UI part in frontend and connection of API will check in another file ->schemas.py

## to run this server file-streamlit run "/Users/priyanka.pathivada/Desktop/AI Production Incident Investigator/app/dashboard/streamlit_app.py" 
import streamlit as st
import requests
from dotenv import load_dotenv

import os
load_dotenv()

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/investigate"
)


st.set_page_config(
    page_title="AI Production Incident Investigator",
    page_icon="🔍",
    layout="wide"
)


st.title("🔍 AI Production Incident Investigator")

st.write(
    "Upload application logs and investigate production failures using AI."
)

st.divider()


# Upload logs
st.subheader("📁 Upload Application Logs")

uploaded_file = st.file_uploader(
    "Choose a log file",
    type=["log", "txt"]
)


# Investigation question
st.subheader("💬 Incident Investigation")

question = st.text_input(
    "Enter your investigation question",
    placeholder="Why did order ORD-1025 fail?"
)


# Investigate button
if st.button("🔎 Investigate", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload a log file.")

    elif not question.strip():
        st.warning("Please enter an investigation question.")

    else:

        logs = uploaded_file.getvalue().decode(
            "utf-8",
            errors="replace"
        )

        payload = {
            "question": question,
            "logs": logs
        }

        try:
            with st.spinner("AI is investigating the incident..."):

                response = requests.post(
                    API_URL,
                    json=payload,
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

            st.success("Investigation completed successfully!")

            # Display uploaded logs
            with st.expander("View Uploaded Logs"):
                st.code(logs, language="text")

            # Log analysis summary
            st.subheader("📊 Log Analysis Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Logs",
                result["total_logs"]
            )

            col2.metric(
                "Errors",
                result["error_count"]
            )

            col3.metric(
                "Warnings",
                result["warning_count"]
            )

            st.write(
                "**Affected Services:**",
                ", ".join(result["affected_services"])
            )

            # Similar historical incidents
            st.subheader("📚 Similar Historical Incidents")

            if result["similar_incidents"]:

                for incident in result["similar_incidents"]:

                    with st.expander(
                        f"{incident['incident_id']} - {incident['service']}"
                    ):

                        st.write("**Description:**")
                        st.write(incident["description"])

                        st.write("**Historical Root Cause:**")
                        st.write(incident["root_cause"])

                        st.write("**Historical Resolution:**")
                        st.write(incident["resolution"])

            else:
                st.info("No similar historical incidents found.")

            # AI investigation report
            st.subheader("🤖 AI Investigation Report")

            st.text(result["report"])

        except requests.exceptions.HTTPError as error:
            if error.response is not None:
                detail = error.response.json().get(
                "detail",
                "Investigation failed."
                )

                st.error(detail)
            else:
                st.error(str(error))

        except requests.exceptions.RequestException as error:
            st.error(f"Unable to connect to the backend: {error}")
