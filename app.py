import streamlit as st
import google.generativeai as genai

# Configure Gemini API
genai.configure(api_key="YOUR_API_KEY")

# Gemini Model
model = genai.GenerativeModel("gemini-2.0-flash")

# Page Config
st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🎤",
    layout="centered"
)

# Sidebar
st.sidebar.title("📌 About")

st.sidebar.write("""
AI Interview Coach helps students prepare for interviews using Gemini AI.
""")

st.sidebar.info("Built with Python + Streamlit + Gemini API")

# Main Title
st.title("🎤 AI Interview Coach")

st.markdown("""
### Prepare smarter for your dream job 🚀
Get AI-generated interview questions instantly.
""")

# Role Input
role = st.text_input(
    "💼 Enter Job Role",
    placeholder="Example: Python Developer"
)

# Skills Input
skills = st.text_area(
    "🛠️ Enter Your Skills",
    placeholder="Python, SQL, Machine Learning, APIs"
)

# Generate Button
if st.button("Generate Questions"):

    prompt = f"""
    Generate interview questions for:

    Role: {role}

    Skills: {skills}

    Include:
    - HR questions
    - Technical questions
    - Behavioral questions
    """

    # Loading Spinner
    with st.spinner("Generating interview questions..."):
        response = model.generate_content(prompt)

    # Success Message
    st.success("Questions generated successfully!")

    # Output
    st.markdown("## 📋 Interview Questions")

    st.write(response.text)

# Footer
st.markdown("---")
st.caption("Built by Gayathri Saxena ")
