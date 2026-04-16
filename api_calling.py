from google import genai
from dotenv import load_dotenv
import os
load_dotenv()
import streamlit as st
api_key=os.environ.get("GEMINI_API")
client=genai.Client(api_key=api_key)
def hintsprovide(file):
    prompt=f"Proved Hints of this code.Not providing solution.Just for idea"
    response=client.models.generate_content(model="gemini-3-flash-preview",
                                       contents=[file,prompt])
    hint=st.markdown(response.text)
    return hint
def Solution(file):
    prompt="Provide a easy solution. Describe for Each  part"
    response=client.models.generate_content(model="gemini-3-flash-preview",
                                       contents=[file,prompt])
    solve=st.markdown(response.text)
    return solve


    

