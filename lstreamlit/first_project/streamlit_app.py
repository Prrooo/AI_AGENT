import streamlit as st
import time
import numpy as np
import pandas as pd

st.title("🎈 My new app")
st.write("hello world")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

data={
    "Name":["Harsh","Rahul","Test","work"],
    "Score":[12,12,1,2],
    "Age":[123,12,12,33]
}

df=pd.DataFrame(
    data
)

'Start long compute'

progress_bar=st.progress(0)
# lt_iteration=st.empty()

for i in (1,100):
    # lt_iteration.text(f"iteration {i}")
    progress_bar.progress(i)
    time.sleep(1)



st.text_input("Enter Your Name: ",key="name")
st.write(st.session_state.name)

map_data = pd.DataFrame(
    np.random.randn(1000, 2) / [50, 50] + [37.76, -122.4],
    columns=['lat', 'lon'])

st.write(df)

st.map(map_data)

x=st.slider('slider widget')
temp_x=st.slider('choose between 100 , 200',min_value=100,max_value=200)

st.write(x*x)

st.text_input("Enter your Secret: ",key="secret",type="password")
if st.checkbox("Show Secret"):
    st.write(st.session_state.secret)



df1 = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
    })

option = st.selectbox('Which number do you like best?',df1['first column'])

'You selected: ', option

add_search=st.sidebar.text_input("Search: ")

add_selectbox = st.sidebar.selectbox("choose options ",('Email', 'Home phone', 'Mobile phone'))

add_slider = st.sidebar.slider(
    'Select a range of values',
    0.0, 100.0, (25.0, 75.0)
)


left_column, right_column,mid_column = st.columns(3)
left_column.button('Press me!')

mid_column.slider('test')

with right_column:
    chosen = st.radio(
        'Sorting hat',
        ("Gryffindor", "Ravenclaw", "Hufflepuff", "Slytherin"))
    st.write(f"You are in {chosen} house!")
