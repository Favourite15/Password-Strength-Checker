import streamlit as st

st.set_page_config(
    page_title="Password Strength Checker",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 Password Strength Checker")
st.write("Check how strong your password is.")

common_passwords = [
    "password",
    "123456",
    "qwerty",
    "admin",
    "welcome",
    "letmein"
]

password = st.text_input("Enter your password", type="password")

if password:
    score = 0
    feedback = []

    if password.lower() in common_passwords:
        st.error("🚨 Extremely Weak: Common password detected!")
    else:
        if len(password) >= 8:
            score += 1
        else:
            feedback.append("Use at least 8 characters")

        if any(char.isupper() for char in password):
            score += 1
        else:
            feedback.append("Add an uppercase letter")

        if any(char.islower() for char in password):
            score += 1
        else:
            feedback.append("Add a lowercase letter")

        if any(char.isdigit() for char in password):
            score += 1
        else:
            feedback.append("Add a number")

        if any(not char.isalnum() for char in password):
            score += 1
        else:
            feedback.append("Add a special character")

        st.progress(score / 5)

        if score <= 2:
            st.error("❌ Weak Password")
        elif score <= 4:
            st.warning("⚠️ Medium Password")
        else:
            st.success("✅ Strong Password")

        if feedback:
            st.subheader("Suggestions to Improve")
            for item in feedback:
                st.write(f"• {item}")
