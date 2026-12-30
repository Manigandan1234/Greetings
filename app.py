import pickle
from pathlib import Path

import pandas as pd
import streamlit as st
import time

MODEL_PATH = Path(__file__).parent / "full_pipeline"


@st.cache_resource
def load_model():
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)




st.title("Happy new year 2027!")

Name = st.text_input("Can I have your sweet name below !")

test = "wish you a very happy new year 2027 "+Name+"\n\n On this special day I would like you remember you and your thoughts with complete gratitude and love";
    
if st.button("🥳 Launch Celebration!", use_container_width=True):
        st.success(test)
        st.balloons()  # Built-in rising balloons
        time.sleep(1)
        st.toast("Cheers to 2027! 🥂 "+Name+"", icon="🎉")
if st.button("❄️ Winter Sparkle Mode", use_container_width=True):
        st.success(test)
        st.toast("Cheers to 2027! 🥂 "+Name+"", icon="🎉" )
        st.snow() 
    
