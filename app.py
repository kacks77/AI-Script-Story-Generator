import os
import streamlit as st
from dotenv import load_dotenv
from generators.gemini_generator import GeminiGenerator
from generators.template_generator import TemplateGenerator
from generators.markov_generator import MarkovGenerator

load_dotenv()

st.set_page_config(page_title="🎬 AI Short Film Script Generator", layout="centered")

st.title("🎥 AI Short-Film Script & Story Generator")

st.markdown("""
Welcome to the **AI Short-Film Script Generator** 🎬  
You can generate film-style scripts using:
- **Gemini AI (Google)** for creative scripts 🧠  
- **Template-based** generator for fixed story structures 🧩  
- **Markov chain** for artistic randomness 🎲
""")

mode = st.selectbox("Select Generation Mode", ["gemini", "template", "markov"])
title = st.text_input("Enter Film Title", "The Last Goodbye")
length = st.selectbox("Select Story Length", ["short", "medium", "long"])

if st.button("🎬 Generate Script"):
    try:
        if mode == "gemini":
            gen = GeminiGenerator()
        elif mode == "markov":
            gen = MarkovGenerator(corpus_path=os.path.join("data", "corpus.txt"))
        else:
            gen = TemplateGenerator(os.path.join("data", "templates.json"))

        with st.spinner("Generating your cinematic story..."):
            script = gen.generate(title=title, length=length)

        st.success("✅ Script Generated!")
        st.subheader("🎞️ Generated Short-Film Script:")
        st.text_area("", script, height=500)

        st.download_button("💾 Download Script", script, file_name=f"{title}.txt")

    except Exception as e:
        st.error(f"⚠️ Error: {e}")