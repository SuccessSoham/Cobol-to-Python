import streamlit as st
from core.llm_client import cobol_to_python
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="COBOL to Python Transpiler 🤖",
    page_icon="✨",
    layout="wide"
)

# Initialize session state for dark mode
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False

# Dark mode toggle in the sidebar
st.sidebar.toggle("Dark Mode 🌙", value=st.session_state.dark_mode, key="dark_mode")

# Custom CSS for light and dark modes
light_mode_css = """
<style>
.stApp {
    background: linear-gradient(to right, #00008B, #ADD8E6);
    color: white;
}
.stTextInput > div > div > input, .stTextArea > div > div > textarea {
    background-color: #f0f2f6;
    color: black;
}
.stButton > button {
    background-color: #4CAF50;
    color: white;
    border-radius: 12px;
    padding: 10px 24px;
}
.title, .welcome-text {
    color: white !important;
}
</style>
"""

dark_mode_css = """
<style>
.stApp {
    background-color: #1e1e1e;
    color: white;
}
.stTextInput > div > div > input, .stTextArea > div > div > textarea {
    background-color: #333333;
    color: white;
}
.stButton > button {
    background-color: #006400;
    color: white;
    border-radius: 12px;
    padding: 10px 24px;
}
.title, .welcome-text {
    color: white !important;
}
</style>
"""

st.markdown(dark_mode_css if st.session_state.dark_mode else light_mode_css, unsafe_allow_html=True)

st.markdown("<h1 class='title'>COBOL to Python Transpiler 🤖</h1>", unsafe_allow_html=True)
st.markdown("<p class='welcome-text'>Welcome to the COBOL to Python Transpiler! ✨ This tool helps you convert your legacy COBOL code into modern Python code.</p>", unsafe_allow_html=True)

api_key = os.getenv("GEMINI_API_KEY")

cobol_code = st.text_area("Enter your COBOL code here", height=300)

if st.button("Transpile to Python 🐍"):
    if api_key and cobol_code:
        with st.spinner("Transpiling your code... ⏳"):
            try:
                python_code = cobol_to_python(cobol_code, api_key)
                st.success("Transpilation successful! ✅")
                st.code(python_code, language="python")
            except Exception as e:
                st.error(f"An error occurred: {e}")
    elif not api_key:
        st.warning("Please set your GEMINI_API_KEY environment variable.")
    else:
        st.warning("Please enter your COBOL code.")

