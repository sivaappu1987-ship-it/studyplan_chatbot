import psycopg2
import streamlit as st
from datetime import datetime
import random

# ---------------- DATABASE CONNECTION ----------------

conn = psycopg2.connect(
    host="localhost",
    database="chatbot",
    user="postgres",
    password="sivadharshan",
    port="5432"
)
cur = conn.cursor()

# ---------------- CREATE TABLE ----------------

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    subject VARCHAR(100),
    study_hours INT
)
""")
conn.commit()

# ---------------- SAVE FUNCTION ----------------

def save_user(name, subject, hours):
    cur.execute(
        "INSERT INTO users (name, subject, study_hours) VALUES (%s, %s, %s)",
        (name, subject, hours)
    )
    conn.commit()

# ---------------- STREAMLIT UI ----------------

st.set_page_config(page_title="AI Study Planner", page_icon="🤖")

st.title("🤖 AI Study Planner Chatbot")

# 👉 USER INPUTS (for DB)
name = st.text_input("Enter your name")
subject = st.text_input("Enter subject")
hours = st.slider("Study hours", 1, 12)

# ---------------- QUICK BUTTONS ----------------

st.write("### 💬 Quick Options")

col1, col2 = st.columns(2)

with col1:
    if st.button("📅 Study schedules"):
        st.session_state.quick_prompt = "Create a study schedule"

    if st.button("📚 Subject planning"):
        st.session_state.quick_prompt = "Help me plan subjects"

    if st.button("🎯 Exam preparation"):
        st.session_state.quick_prompt = "How to prepare for exams"

    if st.button("📝 Revision plans"):
        st.session_state.quick_prompt = "Give me a revision plan"

with col2:
    if st.button("⏰ Time management"):
        st.session_state.quick_prompt = "Help with time management"

    if st.button("😴 Break reminders"):
        st.session_state.quick_prompt = "Give me break reminders"

    if st.button("💡 Motivation"):
        st.session_state.quick_prompt = "Motivate me"

# ---------------- SESSION ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- SHOW CHAT ----------------

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- INPUT ----------------

user_input = st.chat_input("Ask me anything...")

if "quick_prompt" in st.session_state and not user_input:
    user_input = st.session_state.quick_prompt
    del st.session_state.quick_prompt

# ---------------- CHATBOT LOGIC ----------------

def chatbot_response(text):

    text = text.lower()

    greetings = [
        "Hey 👋 Ready to study smarter?",
        "Hello! Let’s build a strong plan 📚",
        "Hi! I’m here to help you 🚀"
    ]

    motivation = [
        "🔥 Consistency beats motivation!",
        "💪 Keep going, you're improving!",
        "🚀 Small steps = big success!"
    ]

    schedules = [
        "📅 Morning → Hard subject\nAfternoon → Practice\nEvening → Revision",
        "📅 2 hrs main subject\n1 hr secondary\n30 min revision"
    ]

    if any(word in text for word in ["hi", "hello", "hey"]):
        return random.choice(greetings)

    elif "motivate" in text:
        return random.choice(motivation)

    elif "schedule" in text or "plan" in text:
        return random.choice(schedules)

    elif "time" in text:
        return "⏰ Use Pomodoro: 25 min study + 5 min break"

    elif "exam" in text:
        return "🎯 Focus important topics + past papers"

    elif "revision" in text:
        return "📝 Revise on Day 1, Day 3, Day 7"

    elif "break" in text:
        return "😴 Take 5–10 min break every 45 mins"

    else:
        return "🤖 Ask me about study plans, exams, or motivation!"

# ---------------- CHAT FLOW ----------------

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    bot_reply = chatbot_response(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": bot_reply}
    )

    with st.chat_message("assistant"):
        st.markdown(bot_reply)

# ---------------- SAVE BUTTON ----------------

if st.button("Save Plan 💾"):
    if name and subject:
        save_user(name, subject, hours)
        st.success("Saved to database ✅")
    else:
        st.warning("Fill all fields ⚠️")

# ---------------- SHOW DATA ----------------

st.write("### 📊 Stored Data")

cur.execute("SELECT * FROM users")
rows = cur.fetchall()

for row in rows:
    st.write(row)