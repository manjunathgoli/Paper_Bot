import streamlit as st
import base64
import docx
import requests

# ===== API Key =====
OPENROUTER_API_KEY = "===== API Key ====="

# ===== Page Layout =====
st.set_page_config(layout="wide")
st.title("📄Paper Bot")

# Two columns: Paper viewer (left) and Chatbot (right)
col1, col2 = st.columns([2, 1])  # Left is bigger than right

# ===== Left Side: Research Paper Viewer =====
with col1:
    st.subheader("Research Paper Viewer")

    uploaded_file = st.file_uploader("Upload a research paper", type=["pdf", "docx", "txt"])

    def display_pdf(file):
        base64_pdf = base64.b64encode(file.read()).decode("utf-8")
        pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="800" type="application/pdf"></iframe>'
        st.markdown(pdf_display, unsafe_allow_html=True)

    def display_docx(file):
        doc = docx.Document(file)
        html_content = ""
        for para in doc.paragraphs:
            html_content += f"<p>{para.text}</p>"
        st.markdown(html_content, unsafe_allow_html=True)

    def display_txt(file):
        text = file.read().decode("utf-8")
        st.text(text)

    if uploaded_file is not None:
        file_type = uploaded_file.name.split(".")[-1].lower()
        if file_type == "pdf":
            display_pdf(uploaded_file)
        elif file_type == "docx":
            display_docx(uploaded_file)
        elif file_type == "txt":
            display_txt(uploaded_file)
        else:
            st.error("Unsupported file type.")

# ===== Right Side: Chatbot =====
with col2:
    st.subheader("Research Chatbot 🤖")

    # Chat history container (scrollable)
    chat_container = st.container()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    # Input box fixed at bottom
    prompt = st.chat_input("Ask your research question...")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Display user's message immediately
        with chat_container:
            with st.chat_message("user"):
                st.markdown(prompt)

        # Send to Claude API
        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "mistralai/mistral-7b-instruct",  # Use cheaper/free model
            "messages": st.session_state.messages,
            "max_tokens": 500
        }

        with chat_container:
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = requests.post(
                        "https://openrouter.ai/api/v1/chat/completions",
                        headers=headers,
                        json=data
                    )

                    if response.status_code == 200:
                        answer = response.json()["choices"][0]["message"]["content"]
                        st.markdown(answer)
                        st.session_state.messages.append({"role": "assistant", "content": answer})
                    else:
                        st.error(f"Error: {response.text}")
