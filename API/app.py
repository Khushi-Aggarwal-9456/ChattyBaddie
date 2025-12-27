from fastapi import FastAPI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes
import uvicorn 
import os 
from dotenv import load_dotenv
load_dotenv()

os.environ["GEMINI_API_KEY"]=os.getenv("GEMINI_API_KEY")
# os.environ["Langchain_API_KEY"]=os.getenv("Langchain_API_KEY")

app=FastAPI(
    title="langchain server",
    version="1.0",
    description="First backend by fastAPI"
)

add_routes(
    app,
    ChatGoogleGenerativeAI(model="gemini-2.5-pro"),
    path="/gemini" #path of API
)

model=ChatGoogleGenerativeAI(model="gemini-2.5-pro")

prompt=ChatPromptTemplate.from_template("write me an essay in 100 words on the topic:{topic}")

add_routes(
    app,
    prompt|model,
    path="/essay" #path of API
)

if __name__=="__main__":
    uvicorn.run(app,host="localhost",port=8000)