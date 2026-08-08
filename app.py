import streamlit as st

# Import modules
from modules.chatbot import ask_ai
from modules.story_generator import generate_story
from modules.quiz_generator import generate_quiz
from modules.object_learning import analyze_object
from modules.digit_recognition import predict_digit
from modules.dashboard import show_dashboard

st.set_page_config(
    page_title="AI Buddy",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------
# Header
# ----------------------------

st.title("🤖 AI Buddy")
st.subheader("Personalized Learning Assistant for Kids")

# ----------------------------
# Sidebar
# ----------------------------

st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Choose an Activity",
    [
        "🏠 Home",
        "🤖 Kids Chatbot",
        "📖 Story Generator",
        "📝 Quiz Generator",
        "🖼️ Learn Through Objects",
        "✍️ Digit Recognition",
        "📊 Dashboard"
    ]
)

# ----------------------------
# Home
# ----------------------------

if menu == "🏠 Home":

    st.markdown("""
## Welcome to AI Buddy!

AI Buddy helps children learn through Artificial Intelligence.

### Features

- 🤖 Kids Chatbot
- 📖 Story Generator
- 📝 Quiz Generator
- 🖼️ Learn Through Objects
- ✍️ Handwritten Digit Recognition
- 📊 LLMOps Dashboard

Choose any feature from the left sidebar.
""")

# ----------------------------
# Chatbot
# ----------------------------

elif menu == "🤖 Kids Chatbot":

    st.header("🤖 Kids Chatbot")

    question = st.text_input(
        "Ask me anything..."
    )

    if st.button("Ask AI"):

        if question:

            with st.spinner("Thinking..."):

                answer = ask_ai(question)

            st.success(answer)

# ----------------------------
# Story Generator
# ----------------------------

elif menu == "📖 Story Generator":

    st.header("📖 Story Generator")

    topic = st.text_input(
        "Enter Story Topic"
    )

    if st.button("Generate Story"):

        if topic:

            with st.spinner("Generating Story..."):

                story = generate_story(topic)

            st.write(story)

# ----------------------------
# Quiz Generator
# ----------------------------

elif menu == "📝 Quiz Generator":

    st.header("📝 Quiz Generator")

    topic = st.text_input(
        "Enter Quiz Topic"
    )

    if st.button("Generate Quiz"):

        if topic:

            with st.spinner("Creating Quiz..."):

                quiz = generate_quiz(topic)

            st.write(quiz)

# ----------------------------
# Learn Through Objects
# ----------------------------

elif menu == "🖼️ Learn Through Objects":

    st.header("🖼️ Learn Through Objects")

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:

        st.image(uploaded_file, width=300)

        if st.button("Analyze"):

            with open("temp.jpg", "wb") as f:
                f.write(uploaded_file.read())

            with st.spinner("Analyzing..."):

                result = analyze_object("temp.jpg")

            st.success(result)

# ----------------------------
# Digit Recognition
# ----------------------------

elif menu == "✍️ Digit Recognition":

    st.header("✍️ Handwritten Digit Recognition")

    uploaded_file = st.file_uploader(
        "Upload a handwritten digit",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_file:

        st.image(uploaded_file, width=200)

        if st.button("Predict Digit"):

            with open("digit.png", "wb") as f:
                f.write(uploaded_file.read())

            digit = predict_digit("digit.png")

            st.success(f"Predicted Digit: {digit}")
# ----------------------------
# Dashboard
# ----------------------------

elif menu == "📊 Dashboard":

    show_dashboard()

st.divider()

st.caption(
    "AI Buddy © 2026 | Personalized Learning Assistant for Kids"
)