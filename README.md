# Cycle Length Predictor (Streamlit)

This repository contains a Streamlit app that predicts menstrual cycle length using a trained Random Forest model saved as `mins.pkl`.

Files
- `min_apps.py` - main Streamlit application (imports and runs on import).
- `streamlit_app.py` - thin entrypoint used by Streamlit deployments.
- `mins.pkl` - trained model (expected to be present in repo root).
- `requirements.txt` - Python dependencies.

Setup
1. Create a virtual environment and install dependencies:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; python -m pip install -r requirements.txt
```

2. (Optional) Configure Gemini API key for AI responses. Set the environment variable `GENAI_API_KEY` (preferred) or `API_KEY`.

```powershell
$env:GENAI_API_KEY = "YOUR_KEY"
```

Run locally

```powershell
streamlit run streamlit_app.py
```

Deploy to Streamlit Cloud
- Add the repository to Streamlit Cloud and set the `GENAI_API_KEY` secret in the app settings.
- Streamlit will use `streamlit_app.py` as the entrypoint.

Notes
- Do NOT commit your API key to the repo. Use environment variables or Streamlit secrets.
- If `mins.pkl` is missing, the app will stop with an error message instructing you to add it.
