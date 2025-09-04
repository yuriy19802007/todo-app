import streamlit as st
import modules.functions as fs

st.title("My To-Do App")
st.subheader("This is my first web app")
st.write("Welcome to my web application.")

todos = fs.get_todos()

for item in todos:
    st.checkbox(item)

st.text_input(label="",placeholder="Add a todo...")











