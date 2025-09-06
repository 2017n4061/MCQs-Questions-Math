import streamlit as st
import random

# Define a pool of math questions with correct answers
questions = [
    {"question": "What is 5 + 7?", "answer": "12"},
    {"question": "What is 9 - 4?", "answer": "5"},
    {"question": "What is 6 * 3?", "answer": "18"},
    {"question": "What is 15 / 3?", "answer": "5"},
    {"question": "What is the square root of 81?", "answer": "9"},
    {"question": "Solve for x: 2x + 3 = 7", "answer": "2"},
    {"question": "What is 7^2?", "answer": "49"},
    {"question": "If a die is rolled, probability of getting 4? (as fraction)", "answer": "1/6"},
    {"question": "What is 25% of 200?", "answer": "50"},
    {"question": "Simplify: 3(2 + 4)", "answer": "18"},
]


def generate_options(correct_answer):
    """Generate 3 random wrong answers and shuffle with the correct one."""
    options = {correct_answer}
    while len(options) < 4:
        if correct_answer.isdigit():
            options.add(str(int(correct_answer) + random.randint(-5, 5)))
        else:
            distractors = ["1/2", "1/4", "1/3", "2/3", "3/4"]
            options.add(random.choice(distractors))
    return list(options)


def new_question():
    q = random.choice(questions)
    options = generate_options(q["answer"])
    random.shuffle(options)
    return {"question": q["question"], "answer": q["answer"], "options": options}


# --- Streamlit App ---
st.set_page_config(page_title="Math Quiz App", page_icon="🧮", layout="centered")
st.title("🧮 Math Quiz App (MCQs)")
st.write("Answer random math questions and track your score!")

# Initialize session state
if "score" not in st.session_state:
    st.session_state.score = 0
if "total_attempts" not in st.session_state:
    st.session_state.total_attempts = 0
if "current_question" not in st.session_state:
    st.session_state.current_question = new_question()
if "last_result" not in st.session_state:
    st.session_state.last_result = ""


# Display question
q = st.session_state.current_question
st.subheader(q["question"])

# Answer selection
user_choice = st.radio("Choose your answer:", q["options"], index=None)

# Submit button
if st.button("Submit Answer") and user_choice is not None:
    st.session_state.total_attempts += 1
    if user_choice == q["answer"]:
        st.session_state.score += 1
        st.session_state.last_result = "✅ Correct!"
    else:
        st.session_state.last_result = f"❌ Wrong! Correct answer: {q['answer']}"

    # Load next question
    st.session_state.current_question = new_question()

    # Force rerun to update UI
    st.rerun()

# Show feedback and score
if st.session_state.last_result:
    st.info(st.session_state.last_result)

if st.session_state.total_attempts > 0:
    accuracy = round((st.session_state.score / st.session_state.total_attempts) * 100, 2)
    st.metric("Your Score", f"{st.session_state.score}/{st.session_state.total_attempts}", f"{accuracy}%")
