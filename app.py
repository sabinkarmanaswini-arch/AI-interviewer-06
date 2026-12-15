import time
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from utils import read_resume, clean_one_line
from ai_helpers import make_questions, score_interview
from avatar import get_minutes_left, create_interviewer, get_conversation_text, AVATAR_ID
from landing import show_landing_page
from auth_ui import show_login_page, show_signup_page


MONA_AVATAR_PATH = Path(__file__).parent / "assets" / "mona-avatar.svg"
MONA_TYPING_DURATION_SECONDS = 1.5


# Configure the initial view before any content is drawn.
if "view" not in st.session_state:
    st.session_state["view"] = "landing"

st.set_page_config(
    page_title="AI Interviewer",
    layout="wide"
)


# Open the interview dashboard without clearing an existing interview session.
def go_to_dashboard():
    st.session_state["view"] = "dashboard"
    st.rerun()


# Return to the landing page without clearing interview session data.
def go_to_landing():
    st.session_state["view"] = "landing"
    st.rerun()


# Open the login or signup view.
def go_to_auth(view):
    st.session_state["view"] = view
    st.rerun()


# Clear interview data without changing the existing interview flow.
def clear_interview_session():
    interview_keys = (
        "step", "chat", "name", "role", "resume_text", "resume_upload",
        "questions", "mode", "agent_id", "answers", "conversation_text",
        "result", "minutes_left", "minutes_checked", "retry_questions",
        "mona_typed_messages",
    )
    for key in interview_keys:
        st.session_state.pop(key, None)
    for key in list(st.session_state.keys()):
        if key.startswith("answer_"):
            st.session_state.pop(key, None)


# Start a fresh authenticated interview session.
def log_in_user(user):
    clear_interview_session()
    st.session_state["auth_email"] = user["email"]
    st.session_state["auth_name"] = user["name"]
    st.session_state["is_demo"] = False
    st.session_state["view"] = "dashboard"
    st.rerun()


# Start a clean demo interview without creating an account.
def start_demo():
    clear_interview_session()
    st.session_state.pop("auth_email", None)
    st.session_state.pop("auth_name", None)
    st.session_state["is_demo"] = True
    st.session_state["view"] = "dashboard"
    st.rerun()


# Sign out and return to the landing page.
def log_out():
    clear_interview_session()
    st.session_state.pop("auth_email", None)
    st.session_state.pop("auth_name", None)
    st.session_state["is_demo"] = False
    st.session_state["view"] = "landing"
    st.rerun()


# Put the app back at the first screen and clear every session value.
def start_over():
    auth_email = st.session_state.get("auth_email")
    auth_name = st.session_state.get("auth_name")
    is_demo = st.session_state.get("is_demo", False)
    st.session_state.clear()
    st.session_state["view"] = "dashboard"
    st.session_state["step"] = "name"
    st.session_state["chat"] = []
    st.session_state["minutes_checked"] = False
    st.session_state["minutes_left"] = None
    if auth_email:
        st.session_state["auth_email"] = auth_email
        st.session_state["auth_name"] = auth_name
    st.session_state["is_demo"] = is_demo
    st.rerun()


# Initialize session memory only once in the browser tab.
def initialize_session():
    if "step" not in st.session_state:
        st.session_state["step"] = "name"
    if "chat" not in st.session_state:
        st.session_state["chat"] = []
    if "minutes_checked" not in st.session_state:
        st.session_state["minutes_checked"] = False
    if "minutes_left" not in st.session_state:
        st.session_state["minutes_left"] = None


# Render one Mona message, optionally showing the typing indicator first.
def show_interviewer_message(text, is_typing=True):
    typed_messages = st.session_state.setdefault("mona_typed_messages", set())
    should_type = is_typing and text not in typed_messages
    with st.chat_message("Mona", avatar=str(MONA_AVATAR_PATH)):
        if should_type:
            with st.spinner("Mona is typing..."):
                time.sleep(MONA_TYPING_DURATION_SECONDS)
        st.write(text)
    if should_type:
        typed_messages.add(text)


# Show the saved chat bubbles in their original order.
def show_chat():
    for message in st.session_state["chat"]:
        if message["who"] == "assistant":
            show_interviewer_message(
                message["text"],
                is_typing=message.pop("typing", False)
            )
        else:
            with st.chat_message("user", avatar=":material/person:"):
                st.write(message["text"])


# Match the dashboard's page chrome to the landing page.
def show_dashboard_styles():
    st.html("""
    <style>
      .stApp { background:#FFFFFF !important; }
      [data-testid="stSidebar"] { display:none; }
      .block-container { padding-top:1rem; max-width:1180px; }
      .st-key-dashboard_topbar {
        background:#FFFFFF; border:1px solid #DCE5F2; border-radius:14px;
        padding:.75rem 1rem; margin-bottom:1.75rem;
        box-shadow:0 10px 28px rgba(16,42,86,.07);
      }
      .st-key-dashboard_topbar p { margin-bottom:0; }
      .st-key-dashboard_topbar button {
        border-radius:8px; font-weight:650;
      }
    </style>
    """)


# Keep account and interview actions in a compact top bar.
def show_dashboard_topbar(show_start_over=True):
    with st.container(key="dashboard_topbar"):
        brand_column, account_column, actions_column = st.columns(
            [1.35, 1.35, 2.3],
            vertical_alignment="center"
        )
        with brand_column:
            st.markdown(":material/psychology: **AI Interviewer**")
        with account_column:
            if st.session_state.get("is_demo"):
                st.caption("Demo session — no account required.")
            else:
                st.caption("Signed in as " + st.session_state["auth_email"])
        with actions_column:
            home_column, restart_column, account_action_column = st.columns(
                3,
                vertical_alignment="center"
            )
            with home_column:
                if st.button(
                    "Home",
                    icon=":material/home:",
                    key="dashboard_home",
                    width="stretch"
                ):
                    go_to_landing()
            with restart_column:
                if show_start_over and st.button(
                    "Start over",
                    icon=":material/restart_alt:",
                    key="dashboard_start_over",
                    width="stretch"
                ):
                    start_over()
            with account_action_column:
                action_label = "Exit demo" if st.session_state.get("is_demo") else "Log out"
                if st.button(
                    action_label,
                    icon=":material/logout:",
                    key="dashboard_logout",
                    width="stretch"
                ):
                    log_out()


# Display a standard unexpected error without exposing Python technical details.
def show_unexpected_error():
    st.error("Something went wrong. Please click Start over and try again.")


# Show the first name screen and accept a valid name.
def show_name_screen():
    st.title("Meet Mona, your AI interviewer", icon=":material/record_voice_over:")
    st.write("Practise a real interview with an AI video interviewer. It takes about 5 minutes.")

    if not st.session_state["minutes_checked"]:
        st.session_state["minutes_checked"] = True
        st.caption("Checking free avatar minutes...")
        try:
            st.session_state["minutes_left"] = get_minutes_left()
        except Exception:
            st.session_state["minutes_left"] = None

    minutes = st.session_state["minutes_left"]
    if isinstance(minutes, int):
        st.write("Free avatar minutes left this month: " + str(minutes))
        if minutes < 2:
            st.warning("The free avatar minutes for this month are used up. You can still practise in Text mode.")
    else:
        st.write("Free avatar minutes left this month: unknown")

    show_chat()
    show_interviewer_message("Hi! What's your name?")
    name = st.chat_input("Type your name and press Enter")
    if name is not None:
        if not name.strip():
            st.error("Please type your name so I know what to call you.")
            return
        try:
            clean_name = clean_one_line(name, 40)
            st.session_state["name"] = clean_name
            st.session_state["chat"].append({"who": "user", "text": clean_name})
            st.session_state["step"] = "role"
            st.rerun()
        except Exception:
            show_unexpected_error()


# Show the role question and save a valid role.
def show_role_screen():
    show_chat()
    name = st.session_state.get("name", "")
    show_interviewer_message(
        "Nice to meet you, " + name + "! Which role are you applying for?"
    )
    st.caption("For example: AI Engineer, Software Developer")
    role = st.chat_input("Type the role, for example AI Engineer")
    if role is not None:
        if not role.strip():
            st.error("Please type the role you are applying for.")
            return
        try:
            clean_role = clean_one_line(role, 60)
            st.session_state["role"] = clean_role
            st.session_state["chat"].append({"who": "user", "text": clean_role})
            st.session_state["step"] = "resume"
            st.rerun()
        except Exception:
            show_unexpected_error()


# Read a chosen PDF and make the three interview questions.
def show_resume_screen():
    show_chat()
    show_interviewer_message("Great. Please upload your resume as a PDF.")
    uploaded = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)",
        type=["pdf"]
    )
    continue_button = st.button("Continue", disabled=uploaded is None)

    if st.session_state.pop("retry_questions", False):
        continue_button = True
        uploaded = st.session_state.get("resume_upload")

    if continue_button:
        resume_text = st.session_state.get("resume_text")
        if resume_text is None:
            try:
                if uploaded is None:
                    st.error("That file is not a PDF. Please upload your resume as a .pdf file.")
                    return
                with st.spinner("Reading your resume..."):
                    resume_text = read_resume(uploaded)
                st.session_state["resume_text"] = resume_text
                st.session_state["resume_upload"] = uploaded
            except Exception as error:
                st.error(str(error))
                return

        try:
            with st.spinner("Writing your interview questions..."):
                questions = make_questions(st.session_state["role"], resume_text)
            st.session_state["questions"] = questions
            st.session_state["chat"].append({
                "who": "assistant",
                "text": "Your 3 questions are ready, " + st.session_state["name"] + ".",
                "typing": True,
            })
            st.session_state["step"] = "choose"
            st.rerun()
        except Exception as error:
            message = str(error)
            if message.startswith("A required API key is missing") or message.startswith("The AI could not"):
                st.error(message)
            else:
                st.error("The AI could not write your questions right now. Please wait a moment and click Try again.")
            if st.button("Try again"):
                st.session_state["retry_questions"] = True
                st.rerun()

    st.caption("Your resume text is sent to an AI service to write your questions. This app does not store it anywhere.")


# Offer video and text interview modes.
def show_choose_screen():
    show_chat()
    show_interviewer_message("How would you like to take the interview?")

    video_column, text_column = st.columns(2)
    minutes = st.session_state["minutes_left"]
    video_disabled = isinstance(minutes, int) and minutes < 2

    with video_column:
        video_clicked = st.button(
            "Start video interview",
            icon=":material/videocam:",
            disabled=video_disabled
        )
        st.caption("Uses up to 2 free avatar minutes. Allow your microphone when the browser asks.")
        if video_disabled:
            st.warning("The free avatar minutes for this month are used up. You can still practise in Text mode.")

    with text_column:
        text_clicked = st.button("Use text mode", icon=":material/chat:")
        st.caption("Same 3 questions, but you type your answers.")

    if video_clicked:
        try:
            with st.spinner("Getting your video interviewer ready..."):
                agent_id = create_interviewer(
                    st.session_state["name"],
                    st.session_state["role"],
                    st.session_state["questions"]
                )
            st.session_state["agent_id"] = agent_id
            st.session_state["mode"] = "video"
            st.session_state["step"] = "video"
            st.rerun()
        except Exception as error:
            st.error(str(error))

    if text_clicked:
        st.session_state["mode"] = "text"
        st.session_state["step"] = "text"
        st.rerun()


# Embed the Beyond Presence interview page and allow the person to finish.
def show_video_screen():
    st.title("Your interview with Mona, " + st.session_state["name"], icon=":material/videocam:")
    st.write(
        "Allow your microphone when your browser asks. The interviewer will greet you and ask 3 short "
        "questions, one at a time. Speak your answer, then wait for the next question. The interview "
        "lasts about 90 seconds and ends by itself after at most 2 minutes."
    )
    agent_id = st.session_state["agent_id"]
    html = (
        '<iframe src="https://bey.chat/' + agent_id + '" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; border-radius:12px;"></iframe>'
    )
    components.html(html, height=620)
    st.link_button(
        "Video not showing? Open it in a new tab",
        "https://bey.chat/" + agent_id
    )
    if st.button("I finished the interview"):
        st.session_state["step"] = "scoring"
        st.rerun()


# Show the three questions and collect typed answers.
def show_text_screen():
    st.title("Text interview for " + st.session_state["role"], icon=":material/chat:")
    st.write("Answer each question in a few sentences.")
    answers = []
    for index, question in enumerate(st.session_state["questions"]):
        st.markdown("**Question " + str(index + 1) + " of 3: " + question + "**")
        answer = st.text_area(
            "Type your answer here",
            key="answer_" + str(index),
            height=150,
            label_visibility="hidden"
        )
        answers.append(answer)

    if st.button("Submit my answers"):
        if not any(answer.strip() for answer in answers):
            st.error("Please answer at least one question before submitting.")
            return
        try:
            st.session_state["answers"] = [answer.strip() for answer in answers]
            st.session_state["step"] = "scoring"
            st.rerun()
        except Exception:
            show_unexpected_error()


# Collect video conversation data, score both modes, and move to the scorecard.
def show_scoring_screen():
    try:
        if st.session_state["mode"] == "video":
            with st.spinner("Collecting what was said in your interview..."):
                conversation = get_conversation_text(st.session_state["agent_id"])
            st.session_state["conversation_text"] = conversation
        else:
            conversation = ""
            for index, answer in enumerate(st.session_state["answers"]):
                conversation += (
                    "Question " + str(index + 1) + ": " +
                    st.session_state["questions"][index] +
                    " Answer " + str(index + 1) + ": " +
                    (answer if answer else "") + "\n"
                )
            st.session_state["conversation_text"] = conversation

        with st.spinner("Scoring your answers..."):
            result = score_interview(
                st.session_state["role"],
                st.session_state["resume_text"],
                st.session_state["questions"],
                conversation
            )
        st.session_state["result"] = result
        st.session_state["step"] = "scorecard"
        st.rerun()
    except Exception as error:
        message = str(error)
        if message.startswith("I couldn't get") or message.startswith("I didn't hear"):
            st.error(message)
            first, second = st.columns(2)
            with first:
                if st.button("Try again"):
                    st.rerun()
            with second:
                if st.button("Use text mode"):
                    st.session_state["mode"] = "text"
                    st.session_state["step"] = "text"
                    st.rerun()
            if message.startswith("I didn't hear"):
                if st.button("Try the video interview again"):
                    st.session_state["step"] = "choose"
                    st.rerun()
            return
        if message.startswith("A required API key is missing") or message.startswith("The AI could not"):
            st.error(message)
        elif message.startswith("The Beyond Presence key") or message.startswith("The free avatar"):
            st.error(message)
        else:
            st.error("The AI could not score your interview right now. Your answers are kept for this session. Please wait a moment and click Try again.")
        if st.button("Try again"):
            st.rerun()


# Display the saved scorecard and offer a complete restart.
def show_scorecard_screen():
    st.title("Your interview scorecard", icon=":material/analytics:")
    st.caption(st.session_state["name"] + " · " + st.session_state["role"])

    result = st.session_state["result"]
    left, right = st.columns(2)
    with left:
        st.metric("Interview score", str(result["interview_score"]) + " / 100")
    with right:
        st.metric("Resume fit for this role", str(result["resume_fit_percent"]) + "%")

    st.subheader("How you did, question by question")
    for index, answer in enumerate(result["answers"]):
        title = "Q" + str(index + 1) + ": " + answer["question"] + "  ·  " + str(answer["score"]) + "/10"
        with st.expander(title):
            st.write("What you said:")
            st.write(answer["summary"])
            st.write("What was missing:")
            if answer["missing"]:
                for point in answer["missing"]:
                    st.write("- " + point)
            else:
                st.write("Nothing important was missing.")

    st.subheader("Skills missing from your resume")
    for skill in result["missing_skills"]:
        st.write("- " + skill)

    st.subheader("One project to add to your resume")
    st.info(result["project_idea"])

    if st.button("Start a new interview"):
        start_over()


# Run the one screen that belongs to the current session step.
if st.session_state["view"] == "landing":
    show_landing_page(
        go_to_dashboard,
        lambda: go_to_auth("login"),
        start_demo,
        bool(st.session_state.get("auth_email")),
    )
elif st.session_state["view"] == "login":
    show_login_page(
        log_in_user,
        lambda: go_to_auth("signup"),
        go_to_landing,
        start_demo,
    )
elif st.session_state["view"] == "signup":
    show_signup_page(
        log_in_user,
        lambda: go_to_auth("login"),
        go_to_landing,
        start_demo,
    )
elif st.session_state["view"] == "dashboard":
    if not st.session_state.get("auth_email") and not st.session_state.get("is_demo"):
        go_to_landing()
    initialize_session()
    show_dashboard_styles()
    show_dashboard_topbar(show_start_over=st.session_state["step"] != "name")
    try:
        step = st.session_state["step"]
        if step == "name":
            show_name_screen()
        elif step == "role":
            show_role_screen()
        elif step == "resume":
            show_resume_screen()
        elif step == "choose":
            show_choose_screen()
        elif step == "video":
            show_video_screen()
        elif step == "text":
            show_text_screen()
        elif step == "scoring":
            show_scoring_screen()
        elif step == "scorecard":
            show_scorecard_screen()
        else:
            start_over()
    except Exception:
        show_unexpected_error()
else:
    go_to_landing()

