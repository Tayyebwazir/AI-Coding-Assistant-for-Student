import os
from dotenv import load_dotenv
import streamlit as st
from langchain.prompts import ChatPromptTemplate
from euriai.langchain import EuriaiChatModel  # fixed import

load_dotenv()

llm = EuriaiChatModel(
    api_key=os.getenv("EURIAI_API_KEY"),
    model="gpt-4.1-nano",
    temperature=0.7,
    max_tokens=300
)

def explain_code(language: str, topic: str, level: str) -> str:
    prompt = ChatPromptTemplate.from_template("""
    You are a helpful AI tutor.
    Explain the topic "{topic}" in {language} for a {level} learner.
    """)
    chain = prompt | llm
    response = chain.invoke({"topic": topic, "language": language, "level": level})
    return response.content if hasattr(response, "content") else str(response)

def debug_code(language: str, code: str) -> str:
    prompt = ChatPromptTemplate.from_template(
        """You are a code reviewer. Find and explain bugs in the following 
        {language} code:
        ```{code}```
        (Provide fixes and examples if necessary)"""
    )
    chain = prompt | llm
    response = chain.invoke({"language": language, "code": code})
    return response.content if hasattr(response, "content") else str(response)


def generate_code(language: str, topic: str, level: str) -> str:
    prompt = ChatPromptTemplate.from_template("""
    You are a coding assistant. Generate a {level}-level example in
    {language} on the topic "{topic}".
    Include comments in the code.
    """)
    chain = prompt | llm
    response = chain.invoke({"topic": topic, "language": language, "level": level})
    return response.content if hasattr(response, "content") else str(response)


# ------------------ Streamlit UI ------------------
st.set_page_config(page_title="AI Coding Assistant", layout="centered")

st.title("🤖 AI Coding Assistant for Student")
st.write("Get explanations, debug your code, or generate new code examples using AI.")

# Task selection
task = st.radio("Choose a task:", ["Explain Code", "Debug Code", "Generate Code"])

# Common input: Language
language = st.selectbox("Programming Language:", ["Python", "Java", "C++", "JavaScript", "C#"])

# Inputs depending on task
topic = None
level = None
code = None

if task == "Explain Code":
    topic = st.text_input("Enter topic (e.g., loops, recursion, OOP):")
    level = st.selectbox("Level:", ["Beginner", "Intermediate", "Advanced"])

elif task == "Debug Code":
    code = st.text_area("Paste your code here:")

elif task == "Generate Code":
    topic = st.text_input("Enter topic (e.g., file handling, recursion):")
    level = st.selectbox("Level:", ["Beginner", "Intermediate", "Advanced"])

# Run button
if st.button("Run"):
    with st.spinner("⏳ Processing..."):
        if task == "Explain Code":
            if topic and level:
                result = explain_code(language, topic, level)
            else:
                st.warning("⚠️ Please provide topic and level.")
                st.stop()
        elif task == "Debug Code":
            if code:
                result = debug_code(language, code)
            else:
                st.warning("⚠️ Please paste some code to debug.")
                st.stop()
        elif task == "Generate Code":
            if topic and level:
                result = generate_code(language, topic, level)
            else:
                st.warning("⚠️ Please provide topic and level.")
                st.stop()

    st.subheader("🔎 Result:")
    st.write(result)
