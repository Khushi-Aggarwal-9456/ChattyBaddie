from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os
from dotenv import load_dotenv
import streamlit as st
load_dotenv()

os.environ["GEMINI_API_KEY"]=os.getenv("GEMINI_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["Langchain_API_KEY"]=os.getenv("Langchain_API_KEY")

#prompt template

prompt=ChatPromptTemplate.from_messages(
    [
        ("system"," you are a helpfull assistant, please help in genreating the response of user queries"),
        ("user","Question:{question}")
    ]
)

# streamlit framework

st.title("Langchain demo with Gemini")
input_text=st.text_input("search the topic you want:")

#gemini LLM

LLM=ChatGoogleGenerativeAI(model="gemini-2.5-pro")
output_parser=StrOutputParser()
chain=prompt|LLM|output_parser

if input_text:
    st.write(chain.invoke({'question':input_text}))
