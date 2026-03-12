import streamlit as st
from groq import Groq
import os

# -----------------------------
# CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="AI Study Companion",
    page_icon="🎓",
    layout="wide"
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)

# -----------------------------
# SESSION STATE
# -----------------------------
if "score" not in st.session_state:
    st.session_state.score = 0

if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# SIDEBAR (STUDENT DASHBOARD)
# -----------------------------
with st.sidebar:

    st.title("📊 Your Learning Progress")

    score = st.session_state.score

    if score < 30:
        level = "Beginner"
    elif score < 70:
        level = "Intermediate"
    else:
        level = "Advanced Learner"

    st.metric("Current Level", level)
    st.metric("Experience Points", f"{score} XP")

    st.progress(min(score / 100, 1.0))

    st.markdown("---")

    st.write("Keep learning to unlock higher levels!")

    if st.button("Reset Progress"):
        st.session_state.score = 0
        st.session_state.messages = []
        st.rerun()

# -----------------------------
# MAIN TITLE
# -----------------------------
st.title("🎓 AI Study Companion")

st.write(
    "Your personal AI-powered study assistant. Ask for explanations, test your knowledge with quizzes, and track your learning progress."
)

# -----------------------------
# TOPIC INPUT
# -----------------------------
topic = st.text_input(
    "Enter a topic you want to study:",
    placeholder="Example: Binary Trees, Photosynthesis, Newton's Laws"
)

col1, col2 = st.columns(2)

# -----------------------------
# LLM FUNCTION
# -----------------------------
def ask_ai(prompt):

    try:

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful study tutor. Explain clearly, simply, and use bullet points where helpful."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
        )

        return completion.choices[0].message.content

    except Exception as e:

        return f"Error: {e}"

# -----------------------------
# EXPLAIN CONCEPT
# -----------------------------
with col1:

    if st.button("Explain the Concept", use_container_width=True):

        if topic:

            with st.spinner("Preparing explanation..."):

                explanation = ask_ai(
                    f"Explain the concept of {topic} in simple terms for a student."
                )

                st.session_state.messages.append(
                    {"role": "assistant", "content": explanation}
                )

                st.session_state.score += 5

                st.rerun()

        else:

            st.warning("Please enter a topic first.")

# -----------------------------
# GENERATE QUIZ
# -----------------------------
with col2:

    if st.button("Generate a Quick Quiz", use_container_width=True):

        if topic:

            with st.spinner("Creating quiz questions..."):

                quiz = ask_ai(
                    f"""
Create a short quiz on {topic}.

Requirements:
- 3 multiple choice questions
- Each question should have 4 options
- Show the correct answers at the end
- Make it suitable for students
"""
                )

                st.session_state.messages.append(
                    {"role": "assistant", "content": quiz}
                )

                st.rerun()

        else:

            st.warning("Please enter a topic first.")

# -----------------------------
# DISPLAY RESPONSE
# -----------------------------
st.divider()

if st.session_state.messages:

    last_message = st.session_state.messages[-1]["content"]

    with st.chat_message("assistant"):
        st.markdown(last_message)

    st.divider()

    if st.button("I understood this 👍 (+10 XP)"):

        st.session_state.score += 10

        st.balloons()

        st.success("Nice work! Keep going.")

else:

    st.info("Start by entering a topic and asking the AI tutor to explain it.")

# -----------------------------
# FOOTER
# -----------------------------
st.caption(
    "Prototype built for AI Engineering Internship | Streamlit + Groq Llama-3"
)