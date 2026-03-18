# AITranslate

A simple, robust **language translation tool** built with Python and Streamlit. AITranslate detects the language of any input text and translates it into a target language using the Google Translate engine via `deep-translator`.

---

## 🚀 Key Features

- **Automatic Language Detection**: Automatically detects the source language using `langdetect`.
- **Translate to Multiple Languages**: Supports translation to English, French, Spanish, Arabic, German, Hindi, Chinese, Japanese, and more.
- **Streamlit Web UI**: Provides a clean, responsive interface for quick translation workflows.
- **Copy-Friendly Output**: Easy to copy translated text directly from the UI.

---

## 🧠 How It Works

The translation logic is implemented in `translator/core.py`:

- `detect_language(text)` uses `langdetect` to infer the source language.
- `translate_text(text, target_lang)` uses `deep_translator.GoogleTranslator` to translate the input text.

The Streamlit app in `app.py` provides the user interface and calls `translate_text` when the user clicks the `Translate` button.

---

## 🛠️ Installation

> Recommended: Use a virtual environment (venv/virtualenv) to isolate dependencies.

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## ▶️ Running the App

Start the Streamlit app with:

```bash
streamlit run app.py
```

Open the URL shown in the terminal (typically `http://localhost:8501`).

---

## 🔧 Project Structure

```
app.py
translator/
  ├── __init__.py
  ├── core.py       # Translation + language detection logic
  ├── utils.py      # Supported language mapping
```

---

## ✅ Supported Languages

The app currently supports the following target languages (via `translator/utils.py`):

- English
- French
- Spanish
- Arabic
- German
- Hindi
- Chinese (Simplified)
- Japanese

---

## 🧪 Extending the Project

To add new languages, update the `LANGUAGES` dictionary in `translator/utils.py` with the appropriate language codes.

To add alternative translation providers (e.g., Azure Translator, OpenAI), implement a new translation backend in `translator/core.py` and wire it into the Streamlit UI.

---

## 📝 Notes

- This project uses the free `deep-translator` Google Translate wrapper; there is no official Google Translate API key required.
- Translation quality depends on the underlying translation service.

---

