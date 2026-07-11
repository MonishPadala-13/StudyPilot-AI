import streamlit as st
from predict import predict_topic
from datetime import date
from chatbot import ask_ai
from utils import classify_topic
from progress import save_progress, load_progress
from planner import (
    generate_study_plan,
    overall_readiness,
    generate_recommendation,
    generate_daily_schedule 

)

# ============================
# Session State
# ============================

if "generated" not in st.session_state:
    st.session_state.generated = False

if "plan" not in st.session_state:
    st.session_state.plan = []

if "readiness" not in st.session_state:
    st.session_state.readiness = 0

if "schedule" not in st.session_state:
    st.session_state.schedule = []

if "topic_results" not in st.session_state:
    st.session_state.topic_results = []

if "recommendation" not in st.session_state:
    st.session_state.recommendation = ""

if "messages" not in st.session_state:
    st.session_state.messages = []

st.set_page_config(
    page_title="AI Exam Strategy Optimizer",
    page_icon="🎓",
    layout="wide"
)

st.sidebar.title("🎓 StudyPilot AI")



st.sidebar.markdown("---")

student_name = st.sidebar.text_input(
    "👤 Student Name"
)

subject = st.sidebar.selectbox(
    "📚 Subject",
    [
        "Mathematics",
        "Physics",
        "Chemistry"
    ]
)



exam_date = st.sidebar.date_input(
    "📅 Exam Date"
)

daily_hours = st.sidebar.slider(
    "⏰ Available Study Hours / Day",
    1,
    12,
    4
)


st.sidebar.markdown("---")
today = date.today()

days_left = (exam_date - today).days

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "📅 Days Left",
        days_left
    )

with col2:
    st.metric(
        "⏰ Daily Study Hours",
        daily_hours
    )

with col3:
    st.metric(
        "📚 Subject",
        subject
    )

st.markdown("---")

st.sidebar.info(
    "Fill your preparation details and let AI generate your personalized study strategy."
)

st.title("🎓 StudyPilot AI")

st.caption(
    "Your Personal AI Study Coach"
)

st.markdown("### Student Details")

student_name = st.text_input("Student Name")

subject = st.selectbox(
    "Choose Subject",
    [
        "Mathematics",
        "Physics",
        "Chemistry"
    ]
)
if subject == "Mathematics":
    topics = ["Algebra", "Calculus", "Probability"]

elif subject == "Physics":
    topics = ["Motion", "Electricity", "Optics"]

else:
    topics = ["Organic", "Inorganic", "Physical"]
st.markdown("---")
st.header("Enter Preparation Details")

topic_inputs = {}

for topic in topics:

    st.subheader(topic)

    hours = st.slider(
        f"{topic} - Hours Studied",
        1,
        10,
        5,
        key=f"{topic}_hours"
    )

    quiz = st.slider(
        f"{topic} - Quiz Score",
        0,
        100,
        70,
        key=f"{topic}_quiz"
    )

    revision = st.slider(
        f"{topic} - Days Since Revision",
        0,
        30,
        5,
        key=f"{topic}_revision"
    )

    confidence = st.slider(
        f"{topic} - Confidence",
        1,
        5,
        3,
        key=f"{topic}_confidence"
    )

    difficulty = st.selectbox(
        f"{topic} - Difficulty",
        [1, 2, 3],
        key=f"{topic}_difficulty"
    )

    topic_inputs[topic] = {
        "hours": hours,
        "quiz": quiz,
        "revision": revision,
        "confidence": confidence,
        "difficulty": difficulty
    }

    st.markdown("---")

if "messages" not in st.session_state:
    st.session_state.messages = []
    
if st.button("🚀 Generate AI Study Plan"):

    # ============================
    # Predict mastery for each topic
    # ============================

    topic_results = []

    for topic, values in topic_inputs.items():

        prediction, probability = predict_topic(
            values["hours"],
            values["quiz"],
            values["revision"],
            values["confidence"],
            values["difficulty"],
            topic
        )

        status = classify_topic(probability)

        topic_results.append({
            "topic": topic,
            "probability": probability,
            "status": status
        })

    # ============================
    # Generate Study Plan
    # ============================
    plan = generate_study_plan(topic_results)
    
    readiness = overall_readiness(topic_results)
    save_progress(
        student_name,
        subject,
        readiness
    )   
    recommendation = generate_recommendation(readiness)
    
    schedule = generate_daily_schedule(
       plan,
       daily_hours
    )

# Save into Session State
    st.session_state.generated = True
    st.session_state.plan = plan
    st.session_state.readiness = readiness
    st.session_state.schedule = schedule
    st.session_state.topic_results = topic_results
    st.session_state.recommendation = recommendation
    # ============================
    # Dashboard
    # ============================

    st.header("📊 Exam Readiness Dashboard")


# =========================================
# Display Results
# =========================================

# ===========================================
# Display Results
# ===========================================

if st.session_state.generated:

    readiness = st.session_state.readiness
    plan = st.session_state.plan
    schedule = st.session_state.schedule
    topic_results = st.session_state.topic_results
    recommendation = st.session_state.recommendation

    # ==========================
    # Dashboard
    # ==========================

    st.header("📊 Exam Readiness Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Overall Readiness",
            f"{readiness:.1f}%"
        )

    with col2:
        st.metric(
            "Topics Analysed",
            len(topic_results)
        )

    st.progress(readiness / 100)

    st.success(recommendation)

    st.markdown("---")

    # ==========================
    # Study Priority
    # ==========================

    st.header("📚 Study Priority")

    for i, item in enumerate(plan, start=1):

        st.subheader(f"{i}. {item['topic']}")

        st.write(
            f"🎯 Mastery Score: {item['probability']*100:.1f}%"
        )

        st.write(
            f"📌 Status: {item['status']}"
        )

        st.write(
            f"⏰ Recommended Study Time: {item['study_time']} Hours"
        )

        st.progress(item["probability"])

        st.markdown("---")

    # ==========================
    # Today's Schedule
    # ==========================

    st.header("🗓️ Today's Study Schedule")

    for i, session in enumerate(schedule, start=1):

        st.subheader(f"{i}. {session['topic']}")

        st.progress(
            session["allocated_hours"] / daily_hours
        )

        st.write(
            f"⏰ Allocate **{session['allocated_hours']} Hours** today"
        )

        st.markdown("---")

    # ==========================
    # AI Study Coach
    # ==========================

    st.header("🤖 AI Study Coach")

    if len(st.session_state.messages) == 0:

        st.session_state.messages.append({

            "role": "assistant",

            "content": f"""
👋 Hello **{student_name}!**

I'm **StudyPilot AI** 🤖

I've analyzed your preparation.

📈 Readiness: **{readiness:.1f}%**

📅 Days Left: **{days_left}**

📚 Subject: **{subject}**

Ask me anything about your preparation!
"""
        })

    # Show previous chat

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input

    prompt = st.chat_input(
        "Ask me anything about your preparation..."
    )

    if prompt:

        st.session_state.messages.append({

            "role": "user",
            "content": prompt

        })

        with st.chat_message("user"):
            st.markdown(prompt)

        context = f"""
Student Name: {student_name}

Subject: {subject}

Days Left: {days_left}

Daily Study Hours: {daily_hours}

Overall Readiness: {readiness:.1f}%

Study Plan:
{plan}

Today's Schedule:
{schedule}

Topic Results:
{topic_results}
"""

        with st.spinner("🤖 StudyPilot AI is thinking..."):

            response = ask_ai(
                prompt,
                context
            )

        st.session_state.messages.append({

            "role": "assistant",
            "content": response

        })

        with st.chat_message("assistant"):
            st.markdown(response)

    st.markdown("---")
    st.header("📈 Progress Tracker")
    history = load_progress(student_name)
    if history.empty:
        st.info("No progress data found for this student.")

    else:
        st.line_chart(
            history.set_index("Date")["Readiness"]
        )
        st.dataframe(history, use_container_width=True)    
     
