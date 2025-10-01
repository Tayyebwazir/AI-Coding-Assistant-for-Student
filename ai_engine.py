import os 
from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate
from euriai import EuriaiLangChainLLM

load_dotenv()

llm = EuriaiLangChainLLM(
    api_key =os.getenv("EURIAI_API_KEY"),
    model = "gpt-4.1-nano",
    temperature = 0.7,
    max_tokens = 300
    
)

def explain_code(language: str, topic: str, level: str) -> str:
    prompt = ChatPromptTemplate.from_template("""
    You are a helpful AI tutor.
    Explain the topic "{topic}" in {language} for a {level} learner.
    """)
    
    chain = prompt | llm
    return chain.invoke({"topic": topic, "language": language, "level": level})




def debug_code(language: str, topic: str) -> str:
    prompt = ChatPromptTemplate.from_template(
        """You are a code reviewer. Find and explain bugs in the following 
        {language} code related to {topic}:
        (Provide example if necessary)"""
    )

    chain = prompt | llm
    response = chain.invoke({"language": language, "topic": topic})
    



def generate_code(language: str, topic: str, level: str) -> str:
    prompt = ChatPromptTemplate.from_template("""
You are a coding assistant. Generate a {level}-level example in
{language} on the topic "{topic}".
Include comments in the code.
""")

    chain = prompt | llm
    
    return chain.invoke({"topic": topic, "language": language,
                         "level": level})    