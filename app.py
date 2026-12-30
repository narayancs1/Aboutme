import streamlit as st

st.set_page_config(page_title="About Me", page_icon="👋")

st.title("Hi, I'm Narayan 👋")
st.subheader("Welcome to my Streamlit app")

st.write("I'm learning to build interactive apps with Streamlit.")

with st.sidebar:
    st.header("About")
    st.write("Add a short bio or links here.")

st.header("What I'm working on")
st.write("- Learning Streamlit\n- Building projects")

if st.button("Say hello"):
    st.success("Hello! Thanks for visiting.")

