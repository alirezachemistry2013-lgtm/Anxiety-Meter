import streamlit as st
import cv2
import mediapipe as mp
import plotly.express as px
from datetime import datetime

st.set_page_config:
    page_title="Anxiety Meter",
    page_icon="🧠",
    layout="wide"


st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
""")
h1, h2, h3 {
    color: #65D6C4;
"""}

div.stButton > button {
    background-color: #16A394;
    color: white;
    border-radius: 10px;
    border: none;
}
</style>
""", unsafe_allow_html=True

st.sidebar.title("🧠 Anxiety Meter")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Questionnaire",
        "Camera Analysis",
        "History",
        "About"
    ]
)

# -----------------------------
# Home Page
# -----------------------------

if page == "Home":

    st.title("🧠 Anxiety Meter")

    st.subheader("Understand your emotional state")

    st.write(
        "Anxiety Meter is a personal self-monitoring "
        "application designed to help users understand "
        "and track their anxiety-related experiences."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.info("📝 Questionnaire")
        st.write("Complete a self-assessment questionnaire.")

    with col2:
        st.info("📷 Camera Analysis")
        st.write("Explore facial movement indicators.")

    st.caption(
        "This application is not a medical diagnostic tool."
    )

# -----------------------------
# Questionnaire Page
# -----------------------------

elif page == "Questionnaire":

    st.title("Anxiety Questionnaire")

    st.write("Answer the following questions.")

    questions = [
        "How often do you feel worried?",
        "How often do you feel restless?",
        "How often do you have difficulty relaxing?",
        "How often do you feel overwhelmed?"
    ]

    answers = []

    for question in questions:

        answer = st.slider(
            question,
            min_value=0,
            max_value=4    value=0
        )

        answers.append(answer)

    if st.button("Calculate Result"):

        score = sum(answers)

        st.metric("Self-reported score", score)

        st.write(
            "This is an experimental score, "
            "not a clinical anxiety assessment."
        )

# -----------------------------
# Camera Analysis Page
# -----------------------------

elif page == "Camera Analysis":

    st.title("Camera Analysis")

    st.write(
        "This section will analyze facial movement "
        "indicators using computer vision."
    )

    camera_image = st.camera_input("Take a picture")

    if camera_image is not None:

        file_bytes = np.asarray(
            bytearray(camera_image.getvalue()),
            dtype=np.uint8
        )

        image = cv2.imdecode(
            file_bytes,
            cv2.IMREAD_COLOR
        )

        if image is not None:

            st.image(
                cv2.cvtColor(
                    image,
                    cv2.COLOR_BGR2RGB
                ),
                caption="Captured Image"
            )

            st.success("Image received successfully!")

# -----------------------------
# History Page
# -----------------------------

elif page == "History":

    st.title("History")

    st.write(
        "Your previous self-assessment results "
        "will appear here in future versions."
    )

# -----------------------------
# About Page
# -----------------------------

elif page == "About":

    st.title("About Anxiety Meter")

    st.write("""
    Anxiety meter is an educational project.

    Technologies:
    - Python
    - Streamlit
    - OpenCV
    - MediaPipe
    - NumPy
    - Plotly
    """)
