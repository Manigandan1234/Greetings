import pickle
from pathlib import Path

import pandas as pd
import streamlit as st
import time
import random
MODEL_PATH = Path(__file__).parent / "full_pipeline"


@st.cache_resource
def load_model():
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)


import streamlit as st
import random

def continuous_snow(num_flakes=30):
    snow_css = """<style>
@keyframes snowfall {
0% { transform: translateY(-10vh) translateX(0px) rotate(0deg); opacity: 0.9; }
50% { transform: translateY(50vh) translateX(20px) rotate(180deg); opacity: 0.8; }
100% { transform: translateY(105vh) translateX(-20px) rotate(360deg); opacity: 0.3; }
}
.snowflake {
position: fixed;
top: -10%;
color: #ffffff;
user-select: none;
pointer-events: none;
z-index: 9999;
animation-name: snowfall;
animation-timing-function: linear;
animation-iteration-count: infinite;
text-shadow: 0 0 5px rgba(255, 255, 255, 0.8);
}
</style>"""

    flakes_html = ""
    symbols = ["❄️", "❅", "❆", "•","🥂","🎉"]

    for _ in range(num_flakes):
        left = random.randint(0, 98)
        duration = round(random.uniform(5, 14), 1)
        delay = round(random.uniform(0, 10), 1)
        size = round(random.uniform(0.8, 1.8), 1)
        symbol = random.choice(symbols)

        flakes_html += f'<div class="snowflake" style="left:{left}%; font-size:{size}rem; animation-duration:{duration}s; animation-delay:-{delay}s;">{symbol}</div>'

    st.markdown(snow_css + flakes_html, unsafe_allow_html=True)

# Call the function anywhere in your app to keep snow falling continuously
continuous_snow(num_flakes=35)

st.title(":yellow[Happy new year 2027!]")

Name = st.text_input(" :green[Can I have your sweet name below !]")

test = "wish you a very happy new year 2027 "+Name+"\n\n On this special day I would like you remember you and your thoughts with complete gratitude and love";
if st.button("❄️ 🥳 :orange[Launch Celebration!]", use_container_width=True):
        st.success(test)
        st.toast(":blue[Cheers to 2027! 🥂 "+Name+"]", icon="🎉" )
        st.snow() 
    
