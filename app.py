
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(
    page_title="Tavor Trail Gear Assistant",
    page_icon="🏕️"
)

st.title("🏕️ Tavor Trail Gear")
st.subheader("AI Customer Support Assistant")

st.write("Ask me anything about our products, delivery, returns, rentals, or repairs.")

question = st.chat_input("Enter your question...")

if question:
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Finding your answer..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"question": question}
                )

                response.raise_for_status()
                data = response.json()

                st.write(data["answer"])

                if data["sources"]:
                    with st.expander("View Sources"):
                        for source in data["sources"]:
                            st.markdown(
                                f"**{source['document']}**"
                            )
                            st.write(source["content"])

            except requests.exceptions.RequestException:
                st.error(
                    "Could not connect to the AI assistant. "
                    "Please make sure the FastAPI server is running."
                )
