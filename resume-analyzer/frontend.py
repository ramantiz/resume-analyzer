import streamlit as st
import requests
import json

# --- Page Config ---
st.set_page_config(page_title="FAANG Resume Analyzer", page_icon="🤖", layout="wide")

# --- Custom CSS ---
st.markdown("""
    <style>
        body {
            background-color: #f7f9fc;
        }
        .stButton>button {
            background-color: #0073e6;
            color: white;
            border-radius: 8px;
            padding: 0.6em 1.2em;
            font-weight: 500;
        }
        .stButton>button:hover {
            background-color: #005bb5;
            color: #fff;
        }
        .block-title {
            font-size: 22px;
            font-weight: 600;
            color: #222;
            margin-top: 20px;
        }
    </style>
""", unsafe_allow_html=True)

# --- Header ---
st.title("🤖 FAANG Resume Analyzer")
st.markdown("### Get AI-powered feedback to make your resume stand out in FAANG applications 🚀")

# --- Layout Split ---
col_left, col_right = st.columns([0.5, 0.5])

# ===========================
# Left side – Upload & Job Context
# ===========================
with col_left:
    st.markdown("#### 📁 Upload Your Resume")
    uploaded_file = st.file_uploader("Upload PDF or Image", type=["pdf", "png", "jpg", "jpeg"])

    st.markdown("#### 💼 Application Details")
    company = st.selectbox(
        "Select Company",
        ["Google", "Meta", "Amazon", "Netflix", "Apple", "Microsoft", "Other"]
    )
    position = st.text_input("Position Title", placeholder="e.g., Software Engineer Intern")
    experience_level = st.radio("Resume Type", ["Student", "Professional", "Manager"])

    analyze_button = st.button("🔍 Analyze My Resume")

# ===========================
# Right side – Results
# ===========================
backend_url = "http://127.0.0.1:8000/api/analyze/"

with col_right:
    if analyze_button and uploaded_file:
        with st.spinner("Analyzing your resume with AI... ⏳"):
            try:
                # Send request to backend
                files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                response = requests.post(backend_url, files=files)
                data = response.json()

                if "feedback" in data:
                    st.success("✅ Analysis Complete!")
                    st.markdown("### 📜 Extracted Resume Text")
                    st.text_area("", data["text"], height=200)

                    # Try parsing JSON feedback
                    try:
                        feedback_json = json.loads(data["feedback"].replace("```json", "").replace("```", ""))
                    except Exception:
                        feedback_json = {"feedback": data["feedback"]}

                    st.markdown("<div class='block-title'>💡 AI Feedback</div>", unsafe_allow_html=True)

                    tab1, tab2, tab3, tab4 = st.tabs(["🧱 Structure", "✍️ Style", "🔑 Keywords", "🚀 Improvements"])

                    with tab1:
                        st.json(feedback_json.get("structure_feedback", {"message": "No structure feedback found."}))

                    with tab2:
                        st.json(feedback_json.get("style_feedback", {"message": "No style feedback found."}))

                    with tab3:
                        st.json(feedback_json.get("keyword_feedback", {"message": "No keyword feedback found."}))

                    with tab4:
                        st.json(feedback_json.get("improvement_suggestions", {"message": "No improvement feedback found."}))


                    st.markdown("---")
                    st.info(f"🎯 Target: {company} — {position or 'Software Engineer'} ({experience_level})")

                else:
                    st.error("❌ No feedback received. Please check backend logs.")
            except Exception as e:
                st.error(f"⚠️ Error: {str(e)}")

    elif analyze_button and not uploaded_file:
        st.warning("📎 Please upload a resume file before analyzing.")
    else:
        st.info("👈 Upload your file and fill in details to get started.")