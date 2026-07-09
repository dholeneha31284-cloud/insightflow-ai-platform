import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api/chat"

st.set_page_config(
    page_title="Enterprise Chat",
    page_icon="💬",
    layout="wide"
)

st.title("💬 Enterprise AI Assistant")

st.caption("Ask Analytics or Enterprise Knowledge questions")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
question = st.chat_input("Ask your question...")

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

        with st.spinner("Thinking..."):

            try:

                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=120
                )

                response.raise_for_status()

                result = response.json()

                answer = result.get("answer", "No answer returned.")

                st.markdown(answer)

                st.divider()

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "Route",
                    result.get("route", "-")
                )

                c2.metric(
                    "Confidence",
                    result.get("confidence", "-")
                )

                c3.metric(
                    "Latency",
                    f"{result.get('execution_time_ms', 0)} ms"
                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except Exception as ex:

                st.error(f"❌ {ex}")