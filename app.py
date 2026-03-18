import streamlit as st
from translator.core import translate_text
from translator.utils import LANGUAGES
st.set_page_config(page_title="AITranslate", page_icon="🌍", layout="centered")

st.title("🌍 AITranslate")
st.markdown("**translation with auto language detection**")

# Input section
source_text = st.text_area("Enter text to translate", height=150)

col1, col2 = st.columns(2)
with col1:
    src_lang = st.selectbox(
        "Source language (auto-detect recommended)", ["Auto"] + list(LANGUAGES.keys())
    )

with col2:
    target_lang_name = st.selectbox("Target language", list(LANGUAGES.keys()))

# Translate button
if st.button("Translate 🚀", type="primary"):
    if source_text.strip():
        with st.spinner("Translating..."):
            result = translate_text(source_text, LANGUAGES[target_lang_name])
            st.success("Translation complete!")

            # Display translated text
            st.subheader("Translated Text:")
            st.text_area("", result, height=150, disabled=True)

            # Copy button
            st.code(result, language=None)
            st.caption("Click above to copy the translated text")
    else:
        st.warning("Please enter some text!")
