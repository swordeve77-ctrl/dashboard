import streamlit as st

# Title
st.title("Judul Website") 
# Header
st.header("Header Website")
# Sub Header
st.subheader("Sub Header Website")
# Text
st.markdown('My First Website') 
st.write("My First Website")
st.write("My First Website", 123)
st.text("My First Website")
st.code("My First Website")
# success
st.success('My First success') 
# error
st.error('My First error') 
# warning
st.warning('My First warning') 
# info
st.info('My First info') 
# exception
st.exception('My First info') 
# help
st.help(range) 

# Image
st.image("streamlit cheatsheet.png")
# Video
st.video("song.mp4")
# Audio
st.audio("rani.mp3")

# Checkbox
if st.checkbox("I'm Checkbox"):
    st.text("checkbox is checked")

# Radio Button
state = st.radio("I'm Radio",["Option A","Option B"])
st.write(state)

# Select Boxes
state = st.selectbox("I'm Select Boxes",["Option A","Option B"])
st.write(state)

# Slider
state = st.slider("I'm Slider",1.,5.)
st.write(state)

# Button
if st.button("I'm Button"):
    st.text("button is pressed")
else:
    st.text("button is not pressed")
    
# Text Input
state = st.text_input("I'm Text Input",type="password")
st.write(state)

# Text Area
state = st.text_area("I'm Text Area")
st.write(state)

# Date time
import datetime
state = st.date_input("Today", datetime.datetime.now() )
st.write(state)


# Json
st.json({'foo': 'bar'})

# Spinner
from time import sleep
with st.spinner("Please wait ......"):
    sleep(2)
    
# Balloons
st.balloons()

# Sidebar
st.sidebar.title("Title Sidebar")

# Expander
st.bar_chart({"data": [1, 5, 2, 6, 2, 1]})

with st.expander("See explanation"):
     st.write("""
         The chart above shows some numbers I picked for you.
         I rolled actual dice for these, so they're *guaranteed* to
         be random.
     """)
     st.image("https://static.streamlit.io/examples/dice.jpg")
# Uploader
uploaded_file = st.file_uploader("Choose a file")
if uploaded_file is not None:
     # To read file as bytes:
     bytes_data = uploaded_file.getvalue()
     st.write(bytes_data)