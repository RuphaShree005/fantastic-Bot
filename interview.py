import streamlit as st
from interview_bot import get_question
from evaluator import evaluate_answer_advanced

st.set_page_config(page_title="AI Interview Simulator", layout="centered")

# STYLE
st.markdown("""
<style>
.big-title {text-align: center; font-size: 40px; font-weight: bold;}
.card {
    padding: 20px;
    border-radius: 15px;
    background-color: #f0f2f6;
    margin: 10px 0;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="big-title">🎤 AI Interview Simulator</div>', unsafe_allow_html=True)

# SESSION 
if "questions" not in st.session_state:
    st.session_state.questions = []

if "current_q" not in st.session_state:
    st.session_state.current_q = 0

if "scores" not in st.session_state:
    st.session_state.scores = []

if "answers" not in st.session_state:
    st.session_state.answers = []

if "started" not in st.session_state:
    st.session_state.started = False

#  SIDEBAR
role = st.sidebar.selectbox(
    "Select Role",
    ["Data Analyst", "Machine Learning", "Software Developer"]
)

if st.sidebar.button("Start Interview"):
    st.session_state.questions = [get_question(role) for _ in range(5)]
    st.session_state.current_q = 0
    st.session_state.scores = []
    st.session_state.answers = []
    st.session_state.started = True

# INTERVIEW 
if st.session_state.started:

    if st.session_state.current_q < 5:

        q_no = st.session_state.current_q + 1
        question = st.session_state.questions[st.session_state.current_q]

        st.markdown(f"### Question {q_no}/5")
        st.markdown(f"**{question}**")

        answer = st.text_area("Your Answer")

        if st.button("Submit Answer"):

            score, feedback = evaluate_answer_advanced(answer, question)

            st.session_state.scores.append(score)
            st.session_state.answers.append((question, answer, score, feedback))

            st.session_state.current_q += 1
            st.rerun()

    #  FINAL DASHBOARD
    else:
        st.success("🎉 Interview Completed!")

        scores = st.session_state.scores
        avg = sum(scores) / len(scores)
        best = max(scores)
        lowest = min(scores)

        # -------- METRICS --------
        col1, col2, col3 = st.columns(3)
        col1.metric("📊 Average", f"{avg:.1f}")
        col2.metric("🏆 Best", best)
        col3.metric("📉 Lowest", lowest)

        st.progress(int(avg))

        #  PERFORMANCE LEVEL 
        if avg > 75:
            st.success("🔥 Excellent Performance")
        elif avg > 50:
            st.warning("⚠️ Good but needs improvement")
        else:
            st.error("❌ Needs serious improvement")

        # ANSWER REVIEW 
        st.subheader("📝 ANSWER REVIEW")

        for i, (q, ans, sc, fb) in enumerate(st.session_state.answers):
            with st.expander(f"Question {i+1} | Score: {sc}"):

                st.write("**Question:**", q)
                st.write("**Your Answer:**", ans)

                st.write("**Feedback:**")
                for f in fb:
                    st.write(f"- {f}")

        #  SUGGESTIONS 
        st.subheader("💡 TO IMPROVE:")

        if avg < 50:
            st.write("👉 Improve basic concepts")
            st.write("👉 Practice structured answers")
            st.write("👉 Add technical keywords")

        elif avg < 75:
            st.write("👉 Add more depth to answers")
            st.write("👉 Explain with examples")
            st.write("👉 Improve clarity")

        else:
            st.write("👉 Keep practicing for perfection")
            st.write("👉 Add real-world examples")
            st.write("👉 Improve confidence")

        # RESTART 
        if st.button("🔄 Restart Interview"):
            st.session_state.started = False
            st.rerun()

else:
    st.info("Click 'Start Interview' to begin 🚀")