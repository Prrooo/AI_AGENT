import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image
import time

st.set_page_config(page_title="Project", page_icon="adla", layout="wide")

st.title("Project")
st.subheader("A showcase of interactive Streamlit skills")
st.markdown("---")

section = st.sidebar.radio(
    "Navigate",
    ["Welcome", "Widgets", "Charts & Data", "Media & Maps", "Interactivity"]
)

if section == "Welcome":
    st.header("xyz")
    st.write(""" buttons, sliders, checkboxes, selectboxes, charts, maps, media, and more. """)

elif section == "Widgets":
    st.header("widgets")
    if st.button("Click"):
        st.balloons()
    agree = st.checkbox("Do you like Streamlit?")
    st.write("Checked:", agree)
    choice = st.radio("Pick your favorite language:", ["Python", "JavaScript", "C++", "Go"])
    st.write("You picked:", choice)
    fruit = st.selectbox("Select a fruit:", ["Apple", "Banana", "Cherry", "Mango"])
    st.write("Selected fruit:", fruit)
    toppings = st.multiselect("Select pizza toppings:", ["Cheese", "Tomato", "Mushroom", "Pepperoni"])
    st.write("Your toppings:", toppings)
    slider_val = st.slider("Choose a number", 0, 100, 25)
    st.write("Slider value:", slider_val)
    name = st.text_input("Enter your name")
    if name:
        st.write(f"Hello, {name}!")

elif section == "Charts & Data":
    st.header("Charts ")
    df = pd.DataFrame(np.random.randn(20, 5), columns=[f"Col {i}" for i in range(5)])
    st.subheader("Data Table")
    st.dataframe(df)
    st.subheader("Line Chart")
    st.line_chart(df)
    st.subheader("Bar Chart")
    st.bar_chart(df)
    st.subheader("Area Chart")
    st.area_chart(df)

elif section == "Media & Maps":
    st.header("Maps")
    try:
        image = Image.open("sample_image.jpg")
        st.image(image, caption="Sample Image", use_column_width=True)
    except:
        st.info("Add a 'sample_image.jpg' file to display an image")
    st.subheader("Map Example")
    map_data = pd.DataFrame(
        np.random.randn(100, 2) / [50, 50] + [37.76, -122.4],
        columns=["lat", "lon"]
    )
    st.map(map_data)

elif section == "Interactivity":
    st.header("Examples")
    number = st.number_input("Pick a number", min_value=0, max_value=100, value=50)
    st.write("Your number:", number)
    password = st.text_input("Enter a password", type="password")
    if password:
        st.write("Password length:", len(password))
    st.slider("Select range", 0, 100, (20, 50))
    st.select_slider("Select a value", options=[10, 20, 30, 40, 50])
    with st.expander("More Options"):
        st.write("You can put anything here, like extra inputs or instructions.")

