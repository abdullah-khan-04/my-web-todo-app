import streamlit as st
import functions

todos = functions.get_todos()


def add_todo():
    to_do = st.session_state['new_todo'] + '\n'
    todos.append(to_do)
    functions.write_todos(todos)


st.title("My TO-DO Web")
st.subheader("You can add todo here.")


for index, todo in enumerate(todos):
    check_box = st.checkbox(todo, key=todo)
    if check_box:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="" , placeholder="Add new todos...",
              on_change=add_todo, key='new_todo')