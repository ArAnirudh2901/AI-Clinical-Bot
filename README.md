# 🩺 AI Clinical Decision Support System

An intelligent clinical chatbot built with **Streamlit** and **Google Gemini**, designed to assist with symptom analysis, lab report interpretation, and AI-generated prescription drafts.

> ⚠️ **Disclaimer:** This project is for **educational purposes only** and is not a replacement for professional medical advice.

---

## ✨ Features

- **AI-Powered Medical Chat** — Describe symptoms and receive AI-generated clinical insights powered by Google Gemini 2.5 Flash.
- **Lab Report Analysis (RAG)** — Upload a PDF lab report and the system extracts, chunks, and retrieves relevant findings using a Retrieval-Augmented Generation pipeline.
- **Prescription Generation** — Automatically generate a structured prescription PDF based on the conversation context.
- **Email Delivery** — Prescriptions are emailed directly to the configured recipient.
- **Download Prescriptions** — Download the generated prescription as a PDF file.

---

## 🏗️ Project Structure

```
ai-clinical-chatbot/
├── app.py                  # Main Streamlit application
├── config.py               # Environment variable loader
├── llm/
│   └── gemini_client.py    # Gemini API client with retry logic
├── rag/
│   ├── pdf_loader.py       # PDF text extraction and chunking
│   ├── vector_store.py     # Vector store creation for embeddings
│   └── retriever.py        # Context retrieval from vector store
├── prescription/
│   └── pdf_generator.py    # Prescription PDF generation
├── email_service/
│   └── email_sender.py     # Email sending via SMTP
├── utils/
│   ├── prompts.py          # System prompt for medical chat
│   └── prescription_prompt.py  # Prompt for prescription generation
├── .env                    # Environment variables (not tracked)
└── .gitignore
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A [Google Gemini API key](https://ai.google.dev/)
- Gmail account with an [App Password](https://support.google.com/accounts/answer/185833) for email delivery

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/ai-clinical-chatbot.git
   cd ai-clinical-chatbot
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install streamlit google-genai python-dotenv langchain langchain-community langchain-google-genai faiss-cpu fpdf2 pymupdf
   ```

4. **Set up environment variables**

   Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_gemini_api_key
   EMAIL_SENDER=your_email@gmail.com
   EMAIL_PASSWORD=your_app_password
   EMAIL_RECEIVER=recipient_email@gmail.com
   ```

### Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## 🔧 Tech Stack

| Component         | Technology                     |
| ----------------- | ------------------------------ |
| Frontend          | Streamlit                      |
| LLM               | Google Gemini 2.5 Flash        |
| RAG Pipeline      | LangChain + FAISS              |
| PDF Generation    | FPDF2                          |
| Email             | Python `smtplib` (Gmail SMTP)  |
| Config Management | python-dotenv                  |

---

## 📄 License

This project is for educational and personal use only.
