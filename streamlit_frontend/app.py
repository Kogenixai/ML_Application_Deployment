import streamlit as st
import requests
import os

# ---------------------------------------------------------
# 🌐 Base URL of FastAPI backend
# ---------------------------------------------------------
# Use environment variable for Docker compatibility
# Falls back to localhost for local development
BASE_URL = os.getenv("FASTAPI_URL", "http://localhost:8000")

st.set_page_config(
    page_title="FastAPI + Streamlit Demo",
    layout="wide"
)

st.title("🚀 Streamlit + FastAPI Integration")
st.caption("Student Management + ML Models (Linear & Logistic Regression)")

# ---------------------------------------------------------
# 📍 Sidebar
# ---------------------------------------------------------
st.sidebar.title("Navigation")
menu = st.sidebar.radio("Choose Section", ["Dashboard", "About"])

# ---------------------------------------------------------
# 📍 Dashboard Layout
# ---------------------------------------------------------
if menu == "Dashboard":
    # Create two columns (left for Student Board, right for ML models)
    col1, col2 = st.columns([2, 2])

    # ---------------- Left: Student Management ----------------
    with col1:
        st.header("🎓 Student Management Board")

        # Fetch all students
        if st.button("Refresh Student List"):
            res = requests.get(f"{BASE_URL}/students")
            if res.status_code == 200:
                students = res.json().get("students", [])
                st.table(students)
            else:
                st.error("Failed to fetch students")

        st.subheader("➕ Add New Student")
        with st.form("add_student"):
            name = st.text_input("Name")
            age = st.number_input("Age", min_value=10, max_value=100, value=20)
            course = st.text_input("Course")
            submitted = st.form_submit_button("Add")
            if submitted:
                data = {"name": name, "age": age, "course": course}
                res = requests.post(f"{BASE_URL}/students", json=data)
                if res.status_code == 200:
                    st.success("Student added!")
                else:
                    st.error(res.json())

        st.subheader("✏️ Update Student")
        sid = st.number_input("Student ID", min_value=1, step=1)
        new_name = st.text_input("New Name")
        new_age = st.number_input("New Age", min_value=10, max_value=100, value=20)
        new_course = st.text_input("New Course")
        if st.button("Update Student"):
            data = {"name": new_name, "age": new_age, "course": new_course}
            res = requests.put(f"{BASE_URL}/students/{sid}", json=data)
            if res.status_code == 200:
                st.success("Student updated!")
            else:
                st.error(res.json())

        st.subheader("🗑️ Delete Student")
        del_id = st.number_input("Delete by ID", min_value=1, step=1, key="delete")
        if st.button("Delete Student"):
            res = requests.delete(f"{BASE_URL}/students/{del_id}")
            if res.status_code == 200:
                st.success("Student deleted!")
            else:
                st.error(res.json())

    # ---------------- Right: ML Models ----------------
    with col2:
        st.header("📈 Linear Regression Predictor")
        st.caption("Enter features for prediction")

        hours_studied = st.number_input("Hours Studied", min_value=0.0, max_value=24.0, value=5.0)

        if st.button("Predict Linear"):
            try:
                payload = {"hours_studied": hours_studied}
                res = requests.post(f"{BASE_URL}/predict/linear", json=payload)
                if res.status_code == 200:
                    st.success(f"Prediction: {res.json()['prediction']:.2f}")
                else:
                    st.error(res.json())
            except Exception as e:
                st.error(f"Error: {e}")

        st.header("📧 Logistic Regression (Spam Classifier)")
        st.caption("Enter email text for prediction")

        email_text = st.text_area("Email Text", "Congratulations! You won a prize...")

        if st.button("Predict Logistic"):
            try:
                payload = {"email_text": email_text}
                res = requests.post(f"{BASE_URL}/predict/logistic", json=payload)
                if res.status_code == 200:
                    pred = res.json()
                    st.success(f"Prediction: {pred['label']} (class={pred['prediction']})")
                else:
                    st.error(res.json())
            except Exception as e:
                st.error(f"Error: {e}")

# ---------------------------------------------------------
# 📍 About Page
# ---------------------------------------------------------
elif menu == "About":
    st.header("ℹ️ About this Project")
    st.write("""
    - **FastAPI** provides backend APIs for students & ML models.  
    - **Streamlit** creates this interactive frontend.  
    - Covers CRUD + ML prediction endpoints.  
    """)
