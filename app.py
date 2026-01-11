import streamlit as st
import numpy as np
import joblib

# Load model and scaler
model = joblib.load("scholarship_model.pkl")
scaler = joblib.load("scaler.pkl")

# Page config
st.set_page_config(page_title="Scholarship Eligibility Predictor", layout="centered")

# ------------------------------
# Page Title
# ------------------------------
st.title("Foreign Scholarship Eligibility Predictor")
st.write("Enter your details below to check eligibility for a foreign scholarship.")

# ------------------------------
# Scholarship Introduction Section
# ------------------------------
st.subheader("About This Scholarship")
with st.expander("Click here to read about the scholarship program"):
    st.markdown("""
Welcome to the **Foreign Scholarship Eligibility Predictor**!

This app helps you determine if you are eligible for various **need-based or merit-based scholarships** abroad.

**Scholarship Highlights:**
- Covers tuition, accommodation, and sometimes living expenses
- For students with strong academic performance and/or financial need
- Requires academic transcripts, recommendation letters, and language proficiency scores

Fill out your details below to see your eligibility.
""")

# ------------------------------
# Scholarship Highlights & Perks
# ------------------------------
st.subheader("Scholarship Highlights & Perks")
with st.expander("Click here to view scholarship highlights and advantages"):
    st.markdown('<div style="border:1px solid #ccc; padding:15px; border-radius:10px; background:#f9f9f9;"><h4>Fully Funded</h4><p>Covers tuition, living expenses, travel, and more.</p></div>', unsafe_allow_html=True)
    st.markdown('<div style="border:1px solid #ccc; padding:15px; border-radius:10px; background:#f0f0f0;"><h4>International Exposure</h4><p>Study at top universities abroad with networking opportunities.</p></div>', unsafe_allow_html=True)
    st.markdown('<div style="border:1px solid #ccc; padding:15px; border-radius:10px; background:#f9f9f9;"><h4>Merit Recognition</h4><p>Rewarding academic excellence, leadership, and extra-curricular achievements.</p></div>', unsafe_allow_html=True)
    st.markdown('<div style="border:1px solid #ccc; padding:15px; border-radius:10px; background:#f0f0f0;"><h4>Career & Mentorship Support</h4><p>Guidance for internships, research, and career development opportunities.</p></div>', unsafe_allow_html=True)

# ------------------------------
# Eligibility Criteria
# ------------------------------
st.subheader("Eligibility Criteria")
with st.expander("Click here to view the eligibility requirements"):
    st.markdown("""
To be eligible for most foreign scholarships, you generally need to meet the following criteria:

**Academic Excellence:**
- High GPA/marks in previous studies
- Relevant academic achievements and awards

**Language Proficiency:**
- IELTS, TOEFL, or PTE scores as required by the program

**Documents Required:**
- Statement of Purpose / Essay
- Letters of Recommendation
- Academic Transcripts & Certificates
- CV / Resume
- Passport / ID
- Financial Documents (for need-based scholarships)

**Other Factors:**
- Research Experience / Extracurriculars
- Early application increases chances
- Targeted country/subject specific requirements

Fill in your details in the sections below to check your eligibility!
""")

# ------------------------------
# How to Apply Section
# ------------------------------
st.subheader("How to Apply")
with st.expander("Click here for step-by-step application guidance"):
    st.markdown("""
1. Search Broadly: Check government programs, universities, and private organizations.
2. Check Eligibility: Verify citizenship, age, degree, and language requirements.
3. Prepare Documents: Gather transcripts, recommendation letters, essays, CV, passport, financial documents.
4. Write SOP / Essays: Highlight goals, achievements, and why you deserve the scholarship.
5. Submit Applications: Apply to multiple scholarships to increase your chances.
6. Follow-Up: Track deadlines and respond to scholarship provider requests.
7. Stay Informed: Check official scholarship websites for updates or changes.
""")

# ------------------------------
# Subject Priorities Section
# ------------------------------
st.subheader("Subject Priorities")
with st.expander("Select your preferred subjects / field of study"):
    subjects = ["Engineering", "Computer Science", "Business", "Medical & Health",
                "Arts & Humanities", "Social Sciences", "Law", "Education", "Natural Sciences", "Other"]
    selected_subjects = st.multiselect("Select your preferred subjects (you can select multiple)", subjects, default=[], key="subjects_multiselect")
    if selected_subjects:
        st.markdown(f"You selected: {', '.join(selected_subjects)}")
    else:
        st.info("No subjects selected yet.")

# ------------------------------
# Personal Information Section
# ------------------------------
st.subheader("Personal Information")
full_name = st.text_input("Full Name", key="full_name_input")
dob = st.date_input("Date of Birth", key="dob_input")
nationality = st.text_input("Nationality", key="nationality_input")
residency = st.selectbox("Residency Status", ["Resident", "Non-Resident", "Other"], key="residency_input")
st.markdown(f"Applicant: {full_name}, DOB: {dob}, Nationality: {nationality}, Residency: {residency}")

# ------------------------------
# Academic Background Section
# ------------------------------
st.subheader("Academic Background")
hs_gpa = st.slider("High School / Undergraduate GPA (2.5 - 4.0)", 2.5, 4.0, 3.5, 0.01, key="hs_gpa_slider")
ielts_score = st.slider("High School IELTS Score (5.5 - 9.0)", 5.5, 9.0, 7.0, 0.1, key="hs_ielts_slider")
st.markdown(f"GPA: {hs_gpa}, IELTS Score: {ielts_score}")

# ------------------------------
# Financial Situation Section
# ------------------------------
st.subheader("Financial Situation (Need-Based)")
family_income = st.number_input("Family Monthly Income (USD)", 2000, 15000, 5000, step=100, key="family_income_input")
monthly_expenses = st.number_input("Monthly Expenses (USD)", 1000, 10000, 3000, step=100, key="monthly_expenses_input")
st.markdown(f"Family Income: ${family_income}, Monthly Expenses: ${monthly_expenses}")

# ------------------------------
# Contact Us Section
# ------------------------------
st.subheader("Contact Us")
with st.expander("Click here for contact information or support"):
    st.markdown("""
Email: scholarshipsupport@example.com
Phone: +1-234-567-890
Website: [www.scholarshipinfo.org](https://www.scholarshipinfo.org)
""")
    name = st.text_input("Your Name", key="contact_name_input")
    email = st.text_input("Your Email", key="contact_email_input")
    message = st.text_area("Your Message", key="contact_message_input")
    if st.button("Send Message", key="send_message_btn"):
        if name and email and message:
            st.success("Thank you! Your message has been sent successfully.")
        else:
            st.error("Please fill out all fields before sending.")

# ------------------------------
# Eligibility Prediction Inputs
# ------------------------------
research = st.selectbox("Research Experience", ["No", "Yes"], key="research_input")
extracurricular = st.selectbox("Extracurricular Activities", ["No", "Yes"], key="extra_input")
research_val = 1 if research == "Yes" else 0
extra_val = 1 if extracurricular == "Yes" else 0

if st.button("Check Eligibility", key="check_eligibility_btn"):
    # Use hs_gpa, ielts_score, family_income instead of undefined gpa, ielts, income
    user_data = np.array([[hs_gpa, ielts_score, family_income, research_val, extra_val]])
    user_data_scaled = scaler.transform(user_data)
    prediction = model.predict(user_data_scaled)
    probability = model.predict_proba(user_data_scaled)[0][1]
    if prediction[0] == 1:
        st.success(f"Eligible for scholarship! Confidence: {probability*100:.2f}%")
    else:
        st.error(f"Not eligible. Confidence: {(1-probability)*100:.2f}%")
