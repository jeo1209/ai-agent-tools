import streamlit as st
from agent.core import run_agent
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="AI Agent with Tools",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Agent with Tools")
st.caption("Multilingual Agent | Web Search | Calculator | File Reader")

with st.sidebar:
    st.header("🛠️ Available Tools")
    st.success("🔍 Web Search")
    st.success("🧮 Calculator")
    st.success("📄 File Reader")
    st.divider()
    st.info("💡 Self-Critique Loop: Agent reviews its own answers automatically.")
    st.divider()
    st.caption("Powered by Groq + LangGraph + LangChain")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and "confidence" in msg:
            color = "green" if msg["confidence"] >= 0.70 else "red"
            st.caption(f"🧠 Confidence Score: :{color}[{msg['confidence']:.0%}]")

if prompt := st.chat_input("Ask me anything... / اسألني أي حاجة..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking... / بفكر..."):
            answer, confidence = run_agent(prompt)
        st.markdown(answer)
        color = "green" if confidence >= 0.70 else "red"
        st.caption(f"🧠 Confidence Score: :{color}[{confidence:.0%}]")

    st.session_state.messages.append({"role": "assistant", "content": answer, "confidence": confidence})