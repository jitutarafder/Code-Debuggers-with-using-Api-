import streamlit as st
from PIL import Image
from api_calling import Solution,hintsprovide
st.title("AI Code Debuger")
st.divider()
with st.sidebar:
   st.header("Options") 
   option=st.selectbox("Select options",options=['Hints','Solutions with code'],index=None)
   button=st.button("Debug Code",type="primary")
file=st.file_uploader('Upload Image',accept_multiple_files=True,type=['png','jpg','jpeg'])
if file:
    col=st.columns(len(file))
    for i,per_pic in enumerate(file):
        with col[i]:
            st.image(per_pic)

if button:
    if  file is None or option==None:
      st.error("Please upload an image and select an option first!")
   
    else:
       with st.container(border=True):
            file=[Image.open(i) for i in file]
            if option=='Hints':
                with st.spinner("Hints Provides"):
                   hintsprovide(file)
            else:
                with st.spinner("Solutions Provides"):
                    st.code(Solution(file))
          




