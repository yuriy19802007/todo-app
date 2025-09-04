import streamlit as st
import modules.functions as fs


todos = fs.get_todos()

def add_todo():
    todo = st.session_state['new_todo'] + '\n'
    todos.append(todo)
    fs.set_todos(todos)

st.title("My To-Do App")
st.subheader("This is my first web app")
st.write("Welcome to my web application.")


for item in todos:
    st.checkbox(item)

st.text_input(label="",placeholder="Add a todo...", on_change=add_todo, key='new_todo')

st.session_state









