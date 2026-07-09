"""
Project : InsightFlow AI Platform
Module  : Streamlit Dashboard

Author  : Dr. Neha Dhole

Description
-----------
Enterprise AI Chat Dashboard.
"""

import requests
import streamlit as st

# ==========================================================
# Configuration
# ==========================================================

API_URL = "http://127.0.0.1:8000/api/chat"

REQUEST_TIMEOUT = 60

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="InsightFlow AI Platform",
    page_icon="🤖",
    layout="wide"
)

# ==========================================================
# Sidebar
# ==========================================================

with st.sidebar:

    st.title("🤖 InsightFlow AI")

    st.caption("Enterprise AI Platform")

    st.success("Databricks Gold Layer")

    st.success("Enterprise RAG")

    st.success("LangGraph")

    st.success("FastAPI")

    st.success("Streamlit")

    st.divider()

    st.subheader("Sample Analytics")

    st.write("• Show monthly revenue")

    st.write("• Show customer growth")

    st.write("• Product performance")

    st.divider()

    st.subheader("Sample Documents")

    st.write("• Refund Policy")

    st.write("• Subscription Guide")

    st.write("• FAQ")

    st.divider()

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()

# ==========================================================
# Header
# ==========================================================

st.title("🤖 InsightFlow AI Platform")

st.caption(
    "Enterprise Analytics & Knowledge Assistant"
)

# ==========================================================
# Chat History
# ==========================================================

if "messages" not in st.session_state:

    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ==========================================================
# Chat Input
# ==========================================================

question = st.chat_input(
    "Ask your enterprise question..."
)

if question:

    st.session_state.messages.append(

        {

            "role": "user",

            "content": question

        }

    )

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching enterprise knowledge..."):

            try:

                response = requests.post(

                    API_URL,

                    json={

                        "question": question

                    },

                    timeout=REQUEST_TIMEOUT

                )

                response.raise_for_status()

                result = response.json()

                answer = result.get(

                    "answer",

                    "No data available for the requested query."

                )

                st.markdown(answer)

                st.session_state.messages.append(

                    {

                        "role": "assistant",

                        "content": answer

                    }

                )

                col1, col2, col3 = st.columns(3)

                with col1:

                    st.metric(

                        "Route",

                        result.get(

                            "route",

                            "-"

                        )

                    )

                with col2:

                    st.metric(

                        "Confidence",

                        f"{result.get('confidence',0)*100:.0f}%"

                    )

                with col3:

                    st.metric(

                        "Status",

                        result.get(

                            "status",

                            "-"

                        )

                    )

                with st.expander(

                    "Response Details"

                ):

                    st.write(

                        "**Source:**",

                        result.get(

                            "source",

                            "N/A"

                        )

                    )

                    st.write(

                        "**Execution Time:**",

                        f"{result.get('execution_time_ms',0)} ms"

                    )

                    st.write(

                        "**Request ID:**",

                        result.get(

                            "request_id",

                            "N/A"

                        )

                    )

                    st.json(result)

            except requests.Timeout:

                st.error(

                    "Request timed out."

                )

            except requests.ConnectionError:

                st.error(

                    "Unable to connect to FastAPI."

                )

            except requests.RequestException as ex:

                st.error(

                    str(ex)

                )

            except Exception:

                st.error(

                    "Unexpected application error."

                )