import streamlit as st
from transformers import pipeline
import difflib

# --- Load Hugging Face grammar correction models ---
@st.cache_resource
def load_small_model():
    return pipeline(
        "text2text-generation",
        model="prithivida/grammar_error_correcter_v1",  # lightweight, good for short text
        framework="pt"
    )

@st.cache_resource
def load_large_model():
    return pipeline(
        "text2text-generation",
        model="vennify/t5-base-grammar-correction",  # better for paragraphs
        framework="pt"
    )

small_model = load_small_model()
large_model = load_large_model()

# --- Sidebar ---
st.sidebar.title("⚙️ Settings")
st.sidebar.markdown("Use the options below to customize the app.")

# Theme toggle (Dark/Light)
theme = st.sidebar.radio("🌗 Choose Theme:", ["Dark", "Light"])

if theme == "Light":
    st.markdown(
        """
        <style>
        body {
            background-color: #ffffff;
            color: #000000;
        }
        .stTextArea textarea {
            background-color: #f9f9f9;
            color: #000000;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
else:  # Dark
    st.markdown(
        """
        <style>
        body {
            background-color: #0e1117;
            color: #ffffff;
        }
        .stTextArea textarea {
            background-color: #262730;
            color: #ffffff;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# Model selection - placed right below Theme
model_choice = st.sidebar.radio(
    "🤖 Model Selection:",
    ["Auto", "Small Model", "Large Model"],
    index=0
)

# Instructions (with updated guidance for model use)
st.sidebar.subheader("ℹ️ Instructions")
st.sidebar.write(
    """
    1. Enter your text in the box.  
    2. Choose a model:  
       - **Auto** → Automatically picks based on text length  
         (Short = Small, Long = Large).  
       - **Small Model** → Best for **short sentences**, **faster** but may miss complex grammar.  
       - **Large Model** → Best for **long paragraphs**, **slower** but more **accurate**.  
    3. Click **Correct Grammar**.  
    4. View corrected text + highlighted changes.  
    """
)

# --- Main UI ---
st.title("📝 AI Grammar Corrector (Smart + Manual Override)")

user_input = st.text_area("✍️ Enter your text:", height=200)

if st.button("✅ Correct Grammar"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter some text to correct.")
    else:
        word_count = len(user_input.split())

        # Decide model
        if model_choice == "Small Model":
            model_used = "Small Model (prithivida/grammar_error_correcter_v1)"
            result = small_model(user_input, max_new_tokens=256, do_sample=False)
        elif model_choice == "Large Model":
            model_used = "Large Model (vennify/t5-base-grammar-correction)"
            result = large_model(user_input, max_new_tokens=512, do_sample=False)
        else:  # Auto
            if word_count <= 25:
                model_used = "Auto → Small Model (prithivida/grammar_error_correcter_v1)"
                result = small_model(user_input, max_new_tokens=256, do_sample=False)
            else:
                model_used = "Auto → Large Model (vennify/t5-base-grammar-correction)"
                result = large_model(user_input, max_new_tokens=512, do_sample=False)

        corrected_text = result[0]['generated_text']

        # Show which model was used
        st.sidebar.success(f"🔎 Model in use: {model_used}")

        # Side-by-side comparison
        st.subheader("📊 Comparison View")
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**📝 Original Text:**")
            st.info(user_input)

        with col2:
            st.markdown("**✔️ Corrected Text:**")
            st.success(corrected_text)

        # Highlight differences
        st.subheader("🔍 Highlighted Changes")
        diff = difflib.ndiff(user_input.split(), corrected_text.split())
        highlighted_text = " ".join([
            f"<span style='color:red;text-decoration:line-through'>{word[2:]}</span>" if word.startswith("- ")
            else f"<span style='color:green;font-weight:bold'>{word[2:]}</span>" if word.startswith("+ ")
            else word[2:]
            for word in diff
        ])
        st.markdown(highlighted_text, unsafe_allow_html=True)
