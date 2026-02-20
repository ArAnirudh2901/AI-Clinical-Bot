import streamlit as st
import tempfile
import os

from llm.gemini_client import get_gemini_response, generate_prescription
from rag.pdf_loader import load_and_chunk_pdf
from rag.vector_store import create_vector_store
from rag.retriever import retrieve_context
from prescription.pdf_generator import generate_prescription_pdf
from email_service.email_sender import send_prescription_email

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="AI Clinical Decision Support System",
    layout="centered"
)

st.title("🩺 AI Clinical Decision Support System")
st.caption("For educational use only. Not a replacement for a medical professional.")

# ---------------- PDF Upload ----------------
uploaded_pdf = st.file_uploader(
    "Upload lab report (PDF)",
    type=["pdf"]
)

lab_context = ""

if uploaded_pdf:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_pdf.read())
        pdf_path = tmp.name

    chunks = load_and_chunk_pdf(pdf_path)

    if not chunks:
        st.warning(
            "No readable text found in the PDF. "
            "The report may be scanned or image-based."
        )
    else:
        vectorstore = create_vector_store(chunks)

        if vectorstore:
            lab_context = retrieve_context(
                vectorstore,
                "Summarize abnormal lab values and important findings"
            )
            st.success("Lab report processed successfully!")
        else:
            st.warning("Unable to create embeddings from the lab report.")

# ---------------- Chat History ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- Chat Input ----------------
user_input = st.chat_input("Describe your symptoms or ask a medical question...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    assistant_response = get_gemini_response(
        user_input=user_input,
        lab_context=lab_context
    )

    st.session_state.messages.append(
        {"role": "assistant", "content": assistant_response}
    )

    with st.chat_message("assistant"):
        st.markdown(assistant_response)

# ---------------- Prescription Section ----------------
st.divider()
st.subheader("📄 Generate Prescription")

if st.button("Generate Prescription"):
    if not st.session_state.messages:
        st.warning("Please describe symptoms before generating a prescription.")
    else:
        with st.spinner("Generating prescription and sending email..."):
            # Get latest user input
            last_user_input = ""
            for msg in reversed(st.session_state.messages):
                if msg["role"] == "user":
                    last_user_input = msg["content"]
                    break

            # Generate prescription text
            prescription_text = generate_prescription(
                user_input=last_user_input,
                lab_context=lab_context
            )

            # Generate PDF
            pdf_path = "prescription.pdf"
            generate_prescription_pdf(prescription_text, pdf_path)

            # Send Email with PDF
            send_prescription_email(pdf_path)

            # Store for download
            st.session_state.prescription_pdf = pdf_path
            st.session_state.prescription_text = prescription_text

            st.success("Prescription generated and emailed successfully!")

# ---------------- Download Prescription ----------------
if "prescription_pdf" in st.session_state:
    with open(st.session_state.prescription_pdf, "rb") as f:
        st.download_button(
            label="⬇️ Download Prescription PDF",
            data=f,
            file_name="AI_Prescription.pdf",
            mime="application/pdf"
        )
