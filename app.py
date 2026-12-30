import pickle
from pathlib import Path

import pandas as pd
import streamlit as st




@st.cache_resource


st.title("Happy new year 2027!")

Name = st.text_input("Can I have your sweet name below !")


if st.button("Wish me"):
    test = "wish you a very happy new year 2027 "+Name+"\n\n On this special day I would like you remember you and your thoughts with complete gratitude and love";
    st.success(test)
