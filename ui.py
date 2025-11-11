import json
import random
import streamlit as st
from evaluator import evaluate_answer

st.set_page_config(page_title="AI Interviewer", page_icon="🤖")

def load_questions(role):
    with open("question_bank.json", "r") as f:
        data = json.load(f)
    return data[role]

def get_expected_keywords(question):
    keywords = {
        "stack and queue": ["stack", "queue", "fifo", "lifo", "data structure"],
        "object-oriented programming": ["class", "object", "inheritance", "polymorphism", "encapsulation"],
        "design patterns": ["reuse", "structure", "behavior", "singleton", "factory"],
        "polymorphism": ["method overriding", "method overloading", "runtime", "compile time"],
        "TCP and UDP": ["connection", "reliable", "unreliable", "stream", "datagram", "packet"]
    }
    for key in keywords:
        if key in question.lower():
            return keywords[key]
    return []

# --- UI Starts ---

st.title("🤖 AI Interviewer")

role = st.selectbox("Select Role:", 
                    ["software_engineer", "web_developer", "data_scientist"],
                    format_func=lambda x: x.replace("_", " ").title())

questions = load_questions(role)

if "current_question" not in st.session_state:
    st.session_state.current_question = random.choice(questions)

st.write("### Question:")
st.write(f"**{st.session_state.current_question}**")

textbox_key = f"answer_{st.session_state.current_question}"

# ✅ VOICE INPUT HANDLING HAPPENS BEFORE TEXTBOX
if st.button("🎤 Speak Instead (Voice Answer)"):
    from voice_input import get_voice_input
    spoken = get_voice_input()
    st.session_state[textbox_key] = spoken  # ✅ safe because textbox not drawn yet
    st.rerun()

# ✅ Now the textbox is drawn (so we do not modify it after this)
user_answer = st.text_area("Your Answer:", height=150, key=textbox_key)

col1, col2 = st.columns(2)

if col1.button("Evaluate Answer"):
    expected_keywords = get_expected_keywords(st.session_state.current_question)
    score, keywords_found, clarity = evaluate_answer(user_answer, expected_keywords)

    st.write("---")
    st.subheader("Feedback")
    if keywords_found:
        st.success(f"You included: **{', '.join(keywords_found)}** ✅")
    else:
        st.warning("Try explaining key concepts next time.")
    st.info(f"🧠 Clarity Score: **{clarity}**")
    st.write(f"🔑 Keyword Score: **{score}** / {len(expected_keywords)}")

if col2.button("Next Question"):
    st.session_state.current_question = random.choice(questions)
    st.rerun()
