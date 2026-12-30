import pickle
from pathlib import Path

import pandas as pd
import streamlit as st



MODEL_PATH = Path(__file__).parent / "full_pipeline"


@st.cache_resource
def load_model():
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)


model = load_model()


st.title("Happy new year 2027!")

Name = st.text_input("Can I have your sweet name below !")


if st.button("Wish me"):
    test = "wish you a very happy new year 2027 "+Name+"\n\n On this special day I would like you remember you and your thoughts with complete gratitude and love";
    st.success(test)
