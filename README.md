# 📄 Paper Bot — Research Paper Viewer & Chat Assistant

Paper Bot is a **Streamlit-powered application** that allows you to **view research papers** (PDF, DOCX, TXT) alongside an **AI-powered chatbot** to assist in understanding and researching academic content.

---

## 🚀 Features

- **Upload & View Papers**  
  - Supported formats: `.pdf`, `.docx`, `.txt`
  - Inline viewer for PDFs
  - HTML rendering for DOCX
  - Plain text display for TXT

- **AI Chatbot for Research Assistance**  
  - Ask questions related to the uploaded research paper
  - Powered by **OpenRouter API** with `mistralai/mistral-7b-instruct` model
  - Chat history persistence during the session

- **Responsive Layout**  
  - **Two-column design**: Paper Viewer (left) & Chatbot (right)
  - Scrollable chat container with user and assistant messages

---

## 📦 Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2️⃣ Create a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # On Mac/Linux
venv\Scripts\activate      # On Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🔑 API Key Setup

This project uses **OpenRouter API** for AI chatbot responses.

1. Get your free API key from [OpenRouter](https://openrouter.ai/).
2. Replace the placeholder in the code:
   ```python
   OPENROUTER_API_KEY = "YOUR_API_KEY_HERE"
   ```

---

## ▶️ Running the App
```bash
streamlit run app.py
```
- The app will open in your browser (default: `http://localhost:8501`).

---

## 📂 Project Structure
```
📄 app.py              # Main Streamlit application
📄 requirements.txt    # Python dependencies
📄 README.md           # Project documentation
```

---

## ⚙️ Requirements
- Python 3.8+
- Streamlit
- python-docx
- requests

Example `requirements.txt`:
```
streamlit
python-docx
requests
```

---

## 🛠 How It Works

1. **Upload Paper** — Load a research paper in PDF/DOCX/TXT format.
2. **View Content** — Display paper in the left panel with proper formatting.
3. **Ask Questions** — Use the chatbot in the right panel to ask about the paper.
4. **Get AI Assistance** — The chatbot uses OpenRouter's API to answer based on your questions.

---

## 📜 License
This project is licensed under the **MIT License** — feel free to use and modify.

---

## 🤝 Contributing
Pull requests are welcome! For major changes, open an issue first to discuss.

---

## 📧 Contact
**Author:** Your Name  
**Email:** your.email@example.com  
**GitHub:** [@your-username](https://github.com/your-username)
