import streamlit as st

st.title("My Streamlit App")
st.write("Hello, world!")
button1 = st.button("Click me!")
if button1:
    st.write("Random text")

like = st.checkbox("Do you like this app?")
button2 = st.button("Submit")
if button2:
    if like:
        st.write("Thanks for your feedback!")
    else:
        st.write("Sorry to hear that.")

animal = st.radio("What's your favorite animal?", ("Cat", "Dog", "Rabbit"))
button3 = st.button("Submit Animal")
if button3:
    st.write(f"Your favorite animal is: {animal}")

colour = st.selectbox("Choose a color:", ("Red", "Green", "Blue"))
button4 = st.button("Submit Color")
if button4:
    st.write(f"Your favorite color is: {colour}")

option = st.multiselect("Select your hobbies:", ["Reading", "Traveling", "Cooking", "Sports"])
button5 = st.button("Submit Hobbies")
if button5:
    st.write(f"Your selected hobbies are: {option}")
