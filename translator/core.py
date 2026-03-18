from deep_translator import GoogleTranslator
from langdetect import detect
def detect_language(text):
    try:
        return detect(text)
    except Exception as e:
        print(f"Error detecting language: {e}")
        return None
    
def translate_text(text: str, target_lang: str = "en") -> str:
    try:
        src = detect_language(text)
        translator = GoogleTranslator(source=src, target=target_lang)
        return translator.translate(text)
    except Exception as e:
        return f"Error: {str(e)}"
