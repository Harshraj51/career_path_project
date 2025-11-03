import streamlit as st
import pandas as pd
from recommend_career import recommend_career

st.set_page_config(page_title="Career Path Recommendation", page_icon="🎓")

st.title("🎓 Career Path & Market Demand Predictor")
st.write("This app helps students choose the best specialization based on job market data.")

# --- User Inputs ---
interest = st.selectbox(
    "Select Your Interest Area:",
    ["Data Science", "Web Development", "AI-ML", "Data Analytics", "Cybersecurity", "Software Development"]
)

skills = st.text_input("Enter your known skills (comma separated):", "python, sql, ml")

if st.button("Get Recommendation"):
    career, courses = recommend_career(interest, skills)

    st.success(f"🎯 Recommended Career Path: **{career}**")

    st.markdown("### 📘 Suggested Courses & Certificates:")
    for c in courses:
        st.markdown(f"- {c}")

    st.markdown("### 🧭 Suggested Learning Roadmap:")
    if career == "Data Science / AI-ML":
        st.markdown("""
        1️⃣ Learn Python, SQL, Statistics  
        2️⃣ Study Machine Learning Algorithms  
        3️⃣ Build ML projects on Kaggle  
        4️⃣ Get certification & internship experience  
        """)
    elif career == "Web Development":
        st.markdown("""
        1️⃣ Learn HTML, CSS, JS  
        2️⃣ Practice Frontend (React) + Backend (Node/Django)  
        3️⃣ Build 3 web projects  
        4️⃣ Prepare for internships  
        """)
    elif career == "Data Analytics":
        st.markdown("""
        1️⃣ Learn Excel, SQL, Power BI  
        2️⃣ Master data visualization tools  
        3️⃣ Work on dashboards  
        4️⃣ Prepare for analyst roles  
        """)
    else:
        st.markdown("""
        1️⃣ Strengthen DSA and OOP concepts  
        2️⃣ Learn frameworks (Spring Boot / Django)  
        3️⃣ Build 2–3 backend projects  
        4️⃣ Prepare for technical interviews  
        """)
