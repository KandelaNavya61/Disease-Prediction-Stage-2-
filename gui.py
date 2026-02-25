import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
from doctor_recommendation import doctor_map
from pdf_report import generate_pdf

BASE = os.path.dirname(__file__) 

df = pd.read_csv(os.path.join(BASE,"data","disease_dataset.csv"))

rf = joblib.load(os.path.join(BASE,"models","random_forest.pkl"))
dt = joblib.load(os.path.join(BASE,"models","decision_tree.pkl"))

causes = pd.read_csv(os.path.join(BASE,"causes.csv"),index_col=0,header=None).to_dict()[1]

symptoms = [c for c in df.columns if c!="disease"]

# UI styling
st.markdown("""
<style>
.main {background-color:#0e1117;color:white;}
.stButton>button {background-color:#00c853;color:white;font-size:18px;}
</style>
""", unsafe_allow_html=True)

st.title("Disease Predictor")

# Sidebar
st.sidebar.header("Patient Info")

name = st.sidebar.text_input("Name")
age = st.sidebar.number_input("Age",0,120)
gender = st.sidebar.selectbox("Gender",["Female","Male","Other"])
blood_group = st.sidebar.selectbox(
    "Blood Group",
    ["Select","A+","A-","B+","B-","AB+","AB-","O+","O-"]
)
contact = st.sidebar.text_input("Contact Number")


# Symptoms selection
selected = []

st.sidebar.header("Select Symptoms")

for s in symptoms:
    if st.sidebar.checkbox(s):
        selected.append(s)

# Predict button
# Initialize session state
if "rf_pred" not in st.session_state:
    st.session_state.rf_pred = None

if "confidence" not in st.session_state:
    st.session_state.confidence = None


# Predict button
if st.sidebar.button("Predict"):

    x = np.zeros(len(symptoms))

    for s in selected:
        x[symptoms.index(s)] = 1

    probs = rf.predict_proba([x])[0]

    top3_idx = probs.argsort()[-3:][::-1]

    classes = rf.classes_

    st.subheader("Top 3 Predictions")

    for i in top3_idx:
        st.write(classes[i], "—", round(probs[i]*100,2), "%")

    rf_pred = classes[top3_idx[0]]

    confidence = probs[top3_idx[0]]*100

    st.session_state.rf_pred = rf_pred
    st.session_state.confidence = confidence


# Show prediction if exists
if st.session_state.rf_pred:

    rf_pred = st.session_state.rf_pred
    confidence = st.session_state.confidence

    st.success("Final Prediction: " + rf_pred)

    st.info("Confidence: " + str(round(confidence,2)) + "%")

    cause = causes.get(rf_pred,"Not available")
    doctor = doctor_map.get(rf_pred,"General Physician")

    st.write("Age:", age)
    st.write("Gender:", gender)
    st.write("Blood Group:", blood_group)
    st.write("Cause:", cause)
    st.write("Recommended Doctor:", doctor)
    st.write("Contact Number:", contact)
    
    


    if st.button("Generate PDF Report"):

        filename = "report.pdf"

        generate_pdf(filename, name, age, gender, blood_group, contact, selected, rf_pred, confidence, doctor)

        st.success("PDF Generated Successfully!")

        with open(filename, "rb") as file:

            st.download_button(
                label="Download PDF Report",
                data=file,
                file_name="Disease_Report.pdf",
                mime="application/pdf",
                key="pdf_download_button"
            )



        


# Show accuracy
with open(os.path.join(BASE,"models","accuracy.txt")) as f:

    st.sidebar.text(f.read())



# import streamlit as st, pandas as pd, numpy as np, joblib, os
# from doctor_recommendation import doctor_map
# from pdf_report import generate_pdf

# BASE = os.path.dirname(__file__)
# df = pd.read_csv(os.path.join(BASE,"data","disease_dataset.csv"))
# rf = joblib.load(os.path.join(BASE,"models","random_forest.pkl"))
# dt = joblib.load(os.path.join(BASE,"models","decision_tree.pkl"))
# causes = pd.read_csv(os.path.join(BASE,"causes.csv"),index_col=0,header=None).to_dict()[1]

# symptoms = [c for c in df.columns if c!="disease"]

# # Modern styling
# st.markdown("""
# <style>
# .main {background-color:#0e1117;color:white;}
# .stButton>button {background-color:#00c853;color:white;font-size:18px;}
# </style>
# """, unsafe_allow_html=True)

# st.title("🧠 AI Disease Predictor")

# st.sidebar.header("Patient Info")
# name = st.sidebar.text_input("Name")
# age = st.sidebar.number_input("Age",0,120)
# gender = st.sidebar.selectbox("Gender",["Male","Female"])

# selected=[]
# st.sidebar.header("Select Symptoms")
# for s in symptoms:
#     if st.sidebar.checkbox(s):
#         selected.append(s)

# if st.sidebar.button("Predict"):
#     x = np.zeros(len(symptoms))
#     for s in selected:
#         x[symptoms.index(s)] = 1

#     # Top-3 predictions
#     probs = rf.predict_proba([x])[0]
#     top3_idx = probs.argsort()[-3:][::-1]
#     classes = rf.classes_

#     st.subheader("Top 3 Predictions")
#     for i in top3_idx:
#         st.write(f"{classes[i]} — {probs[i]*100:.2f}%")

#     rf_pred = classes[top3_idx[0]]
#     confidence = probs[top3_idx[0]]*100

#     st.success(f"Final Prediction: {rf_pred}")
#     st.info(f"Confidence: {confidence:.2f}%")

#     cause = causes.get(rf_pred,"Not available")
#     doctor = doctor_map.get(rf_pred,"General Physician")

#     st.write("Cause:", cause)
#     st.write("Recommended Doctor:", doctor)

#     # Generate PDF
#     if st.button("Generate PDF Report"):
#         filename = os.path.join(BASE,"report.pdf")
#         generate_pdf(filename,name,rf_pred,confidence,doctor)
#         st.success("PDF generated: report.pdf")


# with open(os.path.join(BASE,"models","accuracy.txt")) as f:
#     st.sidebar.text(f.read())
