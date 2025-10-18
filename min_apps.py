import streamlit as st
import pickle
import pandas as pd
import os


api_key = os.getenv("API_KEY")

# Now you can use the api_key variable in your API calls
# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="🌸 mins cause it means alot", page_icon="💗", layout="centered")

# --- CUSTOM PINK THEME STYLING ---
st.markdown("""
    <style>
    body {
        background-color: #ffe6f2;
        color: #4a004e;
        font-family: 'Arial', sans-serif;
    }
    .stButton>button {
        background-color: #ffb6c1;
        color: white;
        border-radius: 12px;
        height: 3em;
        width: 100%;
        border: none;
        font-size: 16px;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #ff91a4;
        color: white;
    }
    .stNumberInput>div>div>input, .stSelectbox>div>div>select {
        background-color: #fff0f5;
        border: 1px solid #ffb6c1;
        border-radius: 10px;
    }
    .main {
        background-color: #ffeaf4;
        border-radius: 20px;
        padding: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# --- TITLE ---
st.title("💗 Cycle Length Predictor")
st.write("Enter the details below to predict your **Length of Cycle** using the trained model.")

# --- LOAD MODEL ---
try:
    with open("mins.pkl", "rb") as file:
        data = pickle.load(file)
        model = data["model"]
        scaler = data["scaler"]

except FileNotFoundError:
    st.error("❌ Model file 'mins.pkl' not found. Please make sure it's in the same directory.")
    st.stop()

# minimal default so later references to `prediction` don't raise NameError
# will be overwritten when the user submits the form and a real prediction is made
prediction = 0.0

# --- INPUT FORM ---
with st.form("cycle_form"):
    st.subheader("🌷 Input Cycle Features")

    CycleNumber = st.number_input("Cycle Number", min_value=1, value=1)
    Group = st.selectbox("Group", ["A", "B", "C", "D"])
    CycleWithPeakorNot = st.selectbox("Cycle With Peak or Not", ["Yes", "No"])
    ReproductiveCategory = st.selectbox("Reproductive Category", ["Pre", "Peri", "Post"])
    EstimatedDayofOvulation = st.number_input("Estimated Day of Ovulation", min_value=0, max_value=60, value=14)
    LengthofLutealPhase = st.number_input("Length of Luteal Phase", min_value=0, max_value=20, value=14)
    FirstDayofHigh = st.number_input("First Day of High", min_value=0, max_value=30, value=10)
    TotalNumberofHighDays = st.number_input("Total Number of High Days", min_value=0, max_value=30, value=3)
    TotalHighPostPeak = st.number_input("Total High Post Peak", min_value=0, max_value=10, value=2)
    TotalNumberofPeakDays = st.number_input("Total Number of Peak Days", min_value=0, max_value=10, value=1)
    TotalDaysofFertility = st.number_input("Total Days of Fertility", min_value=0, max_value=40, value=12)
    TotalFertilityFormula = st.number_input("Total Fertility Formula", min_value=0.0, value=10.0)
    LengthofMenses = st.number_input("Length of Menses", min_value=0, max_value=10, value=5)
    MensesScoreDayOne = st.number_input("Menses Score Day One", min_value=0, max_value=10, value=3)
    MensesScoreDayTwo = st.number_input("Menses Score Day Two", min_value=0, max_value=10, value=3)
    MensesScoreDayThree = st.number_input("Menses Score Day Three", min_value=0, max_value=10, value=2)
    MensesScoreDayFour = st.number_input("Menses Score Day Four", min_value=0, max_value=10, value=1)
    MensesScoreDayFive = st.number_input("Menses Score Day Five", min_value=0, max_value=10, value=1)
    TotalMensesScore = st.number_input("Total Menses Score", min_value=0, max_value=50, value=10)
    NumberofDaysofIntercourse = st.number_input("Number of Days of Intercourse", min_value=0, max_value=30, value=2)
    IntercourseInFertileWindow = st.selectbox("Intercourse In Fertile Window", ["Yes", "No"])
    UnusualBleeding = st.selectbox("Unusual Bleeding", ["Yes", "No"])

    submitted = st.form_submit_button("💖 Predict Length of Cycle")

# --- HELPER FUNCTION TO ENCODE CATEGORICALS ---
def encode_value(val):
    return 1 if val in ["Yes", "A", "Pre"] else 0

# --- WHEN USER SUBMITS ---
if submitted:
    input_data = pd.DataFrame([[
        CycleNumber,
        encode_value(Group),
        encode_value(CycleWithPeakorNot),
        encode_value(ReproductiveCategory),
        EstimatedDayofOvulation,
        LengthofLutealPhase,
        FirstDayofHigh,
        TotalNumberofHighDays,
        TotalHighPostPeak,
        TotalNumberofPeakDays,
        TotalDaysofFertility,
        TotalFertilityFormula,
        LengthofMenses,
        MensesScoreDayOne,
        MensesScoreDayTwo,
        MensesScoreDayThree,
        MensesScoreDayFour,
        MensesScoreDayFive,
        TotalMensesScore,
        NumberofDaysofIntercourse,
        encode_value(IntercourseInFertileWindow),
        encode_value(UnusualBleeding)
    ]], columns=[
        'CycleNumber', 'Group', 'CycleWithPeakorNot', 'ReproductiveCategory',
        'EstimatedDayofOvulation', 'LengthofLutealPhase', 'FirstDayofHigh',
        'TotalNumberofHighDays', 'TotalHighPostPeak', 'TotalNumberofPeakDays',
        'TotalDaysofFertility', 'TotalFertilityFormula', 'LengthofMenses',
        'MensesScoreDayOne', 'MensesScoreDayTwo', 'MensesScoreDayThree',
        'MensesScoreDayFour', 'MensesScoreDayFive', 'TotalMensesScore',
        'NumberofDaysofIntercourse', 'IntercourseInFertileWindow',
        'UnusualBleeding'
    ])

    # --- PREDICT ---
    try:
        scaled_input = scaler.transform(input_data)
        prediction = model.predict(scaled_input)[0]

        st.success(f"🌸 **Predicted Length of Cycle:** {prediction:.2f} days")
    except Exception as e:
        st.error(f"❌ Prediction failed: {e}")
    
import google.generativeai as genai

# --- Configure Gemini from environment ---
# Prefer GENAI_API_KEY but fall back to API_KEY for compatibility
GENAI_API_KEY = os.getenv("GENAI_API_KEY") or os.getenv("API_KEY")
if GENAI_API_KEY:
    genai.configure(api_key=GENAI_API_KEY)
    genai_available = True
else:
    genai_available = False

def get_gemini_response(prediction, user_data):
    """Generate a funny but useful response from Gemini"""
    # If the SDK isn't configured (no API key), return a local fallback.
    if not genai_available:
        return (
            "Gemini is not configured. I couldn't reach the model right now, "
            "but remember: stay hydrated, rest when you need to, and track changes in your cycle."
        )
    prompt = f"""
    You are a witty but insightful health assistant.
    A user’s menstrual cycle prediction is {prediction:.2f} days.
    The user is in the {user_data['ReproductiveCategory']} category
    and reported {user_data['TotalDaysofFertility']} fertility days,
    and {'unusual bleeding' if user_data['UnusualBleeding']=='Yes' else 'no unusual bleeding'}.

    Give a short, funny but genuinely helpful piece of advice about maintaining balance,
    hydration, and cycle awareness — like a caring friend with humor.
    """
    # Try the more capable model first; if it's not available, fall back to the
    # simpler 'gemini' model. Catch the specific API error if model isn't found.
    try:
        response = genai.GenerativeModel("gemini-pro").generate_content(prompt)
    except Exception as e:
        # If the model isn't available (404) or any error occurs, try the
        # simpler 'gemini' model as a fallback.
        try:
            response = genai.GenerativeModel("gemini").generate_content(prompt)
        except Exception as e2:
            # Return a friendly fallback message instead of raising so the app
            # remains usable offline or without the API working.
            return (
                "I couldn't reach Gemini right now, but remember: stay hydrated, "
                "rest when you need to, and track changes in your cycle."
            )

    return response.text



    # Prepare user data for Gemini
user_data = {
        "ReproductiveCategory": ReproductiveCategory,
        "TotalDaysofFertility": TotalDaysofFertility,
        "UnusualBleeding": UnusualBleeding
    }

# Only call Gemini if we have a real prediction (i.e., after user submission).
# If prediction is still the default 0.0 (no submission), skip calling the API.
if prediction != 0.0:
    # Get Gemini’s witty advice
    gemini_text = get_gemini_response(prediction, user_data)
    st.markdown("### 🤖 Gemini Says:")
    st.info(gemini_text)

print("App is running...")