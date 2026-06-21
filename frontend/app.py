import streamlit as st
import requests

st.set_page_config(
    page_title="Medical RAG Chatbot",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Medical RAG Chatbot")
st.write("Upload medical PDFs and ask questions about them.")


with st.sidebar:

    st.header("Documents")

    try:
        uploaded_file = st.file_uploader(
            "Upload PDF",
            type=["pdf"]
        )

        if uploaded_file:
            files = {
                "file": (uploaded_file.name, uploaded_file, "application/pdf")
            }

            response = requests.post("http://localhost:8000/documents/upload", files=files)

            if response.status_code == 200:
                st.success("Document uploaded successfully.")

                st.json(response.json())
    except Exception as e:
        st.error(f"Upload failed: {e}")


if "messages" not in st.session_state:
    st.session_state.messages = []

try:
    user_question = st.chat_input("Ask a medical question...")

    if user_question:
        response = requests.post(
            "http://localhost:8000/chat/ask",
            json={"question": user_question},
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()
            answer = data.get("answer")
            sources = data.get("sources", [])

            if answer is None:
                raise ValueError("No answer returned from chat API.")

            if sources:
                with st.expander("Sources"):
                    for source in sources:
                        st.write(f"{source['source']} (Page {source['page']})")

            st.session_state.messages.append({"role": "user", "content": user_question})
            st.session_state.messages.append({"role": "assistant", "content": answer})

        else:
            st.error(f"Chat API error {response.status_code}: {response.text}")

    for message in st.session_state.messages:
        with st.chat_message(message['role']):
            st.write(message['content'])

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

except Exception as e:
    st.error(f"Chat error: {e}")


docs = []
response = requests.get("http://localhost:8000/documents")
if response.status_code == 200:
    docs = response.json() or []

st.sidebar.subheader("Uploaded Documents")

for d in docs:
    col1, col2 = st.sidebar.columns(2)

    col1.write(d["document_id"])
    
    if col2.button("Delete", key=d["document_id"]):
        requests.delete(f"http://localhost:8000/documents/{d['document_id']}")

        st.rerun()