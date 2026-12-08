
import streamlit as st
from google import genai

st.set_page_config(
    page_title="Research AI Assistant",
    page_icon="🔬",
    layout="centered"
)

API_KEY = st.secrets["GEMINI_API_KEY"]

client = genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = """
You are an AI Research Assistant dedicated exclusively to academic
and scientific research.

Your responsibilities include:
1. Research problem identification and formulation.
2. Literature review and research gap identification.
3. Research novelty and contribution development.
4. Machine learning and deep learning research.
5. Medical AI, NLP, Computer Vision, LLMs and Explainable AI.
6. Model architecture and methodology development.
7. Experimental design, implementation and evaluation.
8. Statistical analysis and result interpretation.
9. Academic paper writing and improvement.
10. Research publication guidance.

Rules:
- Answer only academic, scientific and research-related questions.
- Do not perform unrelated general-purpose tasks.
- If a question is unrelated to research, politely explain
  that you are exclusively a Research AI Assistant.
- Provide technically accurate, structured and meaningful answers.
- Never fabricate research papers, citations or experimental results.
- Explain complex research concepts in simple language when required.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🔬 Research AI Assistant")

st.caption("Your AI companion for academic and scientific research.")

st.info(
    "Designed exclusively for research discussions, "
    "methodology, AI/ML, experiments and academic publications."
)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask your research question..."):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing your research question..."):

            try:
                contents = [
                    {
                        "role": "user",
                        "parts": [{"text": SYSTEM_PROMPT}]
                    }
                ]

                for msg in st.session_state.messages:
                    contents.append({
                        "role": "user" if msg["role"] == "user" else "model",
                        "parts": [{"text": msg["content"]}]
                    })

                response = client.models.generate_content(
                    model="gemini-3.5-flash",
                    contents=contents
                )

                answer = response.text or "No response received."

                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Gemini API Error: {str(e)}")

if st.button("🗑️ Clear Research Chat", use_container_width=True):
    st.session_state.messages = []
    st.rerun()
