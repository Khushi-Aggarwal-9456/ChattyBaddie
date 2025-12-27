import streamlit as st
import requests
output:{

}

def get_gemini_response(input_text):
    response=requests.post("http://localhost:8000/essay/invoke",json={'input':{'topic':input_text}})
    

    return response.json()['output']['content']

# streamlit framework

st.title("Langchain implementation using gemini")
input_text=st.text_input("Write an essay on:")
# st.write(get_gemini_response(input_text))

if input_text:
    with st.spinner("Generating response..."):
        st.write(get_gemini_response(input_text))

