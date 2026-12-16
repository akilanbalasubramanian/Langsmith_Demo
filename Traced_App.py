import os
from dotenv import load_dotenv

load_dotenv()


from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_template("Explain {topic} in few sentences.")
model = ChatOpenAI(model="gpt-4o-mini")
chain = prompt | model | StrOutputParser()

prompts = [
    {"topic": "ChatGPT"},{"topic": "Gemini AI"}, {"topic": "Claude AI"}, {"topic": "Grok"}]

# This run is automatically recorded in LangSmith.

for prompt in prompts:
    print("\n")
    print(chain.invoke(prompt))