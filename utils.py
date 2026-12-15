import os

import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader


# Load the local .env file once when this module is imported.
load_dotenv()


# Find an API key in the environment or Streamlit deployment secrets.
def get_key(name):
    value = os.getenv(name)
    if value:
        return value
    try:
        value = st.secrets[name]
    except Exception:
        value = None
    if not value:
        raise Exception("A required API key is missing. Open your .env file, add " + name + ", and restart the app.")
    return value


# Read a PDF from memory and stop if it is damaged or contains no usable text.
def read_resume(uploaded_file):
    try:
        if not uploaded_file.name.lower().endswith(".pdf"):
            raise Exception("That file is not a PDF. Please upload your resume as a .pdf file.")
        reader = PdfReader(uploaded_file)
        if reader.is_encrypted:
            raise Exception("I couldn't open this PDF. It may be damaged or password-protected. Please try another file.")
        parts = []
        for page in reader.pages:
            parts.append(page.extract_text() or "")
        text = "\n\n".join(parts).strip()
    except Exception as error:
        message = str(error)
        if message.startswith("That file is not") or message.startswith("I couldn't open"):
            raise Exception(message)
        raise Exception("I couldn't open this PDF. It may be damaged or password-protected. Please try another file.")

    if len(text) < 100:
        raise Exception("I couldn't find any text in this PDF. It may be a scanned picture. Please upload a PDF where you can select and copy the text.")
    return text[:6000]


# Remove line breaks and repeated spaces, then keep text within a safe length.
def clean_one_line(text, max_length):
    if text is None:
        return ""
    cleaned = " ".join(str(text).replace("\r", " ").replace("\n", " ").split())
    return cleaned[:max_length]
