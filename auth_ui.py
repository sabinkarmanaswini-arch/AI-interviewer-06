import sqlite3

import streamlit as st

from auth import authenticate, create_account


# Apply the blue-and-white appearance only while an authentication screen is shown.
def _show_auth_styles():
    st.html("""
    <style>
      .stApp { background:#F4F8FF; color:#172B4D; }
      [data-testid="stSidebar"] { display:none; }
      .st-key-auth_page {
        max-width:1040px; margin:2rem auto; padding:2rem;
        background:#FFFFFF; border:1px solid #DCE5F2; border-radius:20px;
        box-shadow:0 20px 55px rgba(16,42,86,.10);
      }
      .st-key-auth_form_card {
        border:1px solid #DCE5F2; border-radius:16px; padding:1.5rem;
        box-shadow:0 12px 32px rgba(16,42,86,.07);
      }
      .st-key-auth_page h1, .st-key-auth_page h2,
      .st-key-auth_page h3 { color:#102A56; }
      .st-key-auth_page p, .st-key-auth_page li,
      .st-key-auth_page label, .st-key-auth_page small { color:#475569; }
      .st-key-auth_page input {
        background:#FFFFFF; border-color:#CBD8EA; border-radius:8px; color:#172B4D;
      }
      .st-key-auth_page button[kind="primary"] {
        background:#2563EB; border-color:#2563EB; border-radius:8px;
        min-height:44px; font-weight:700;
      }
      .st-key-auth_page button[kind="secondary"] {
        background:#FFFFFF; color:#2563EB; border-color:#2563EB; border-radius:8px;
      }
    </style>
    """)


# Show the shared product introduction beside an account form.
def _show_auth_intro():
    st.markdown("### :material/psychology: AI Interviewer")
    st.title("Prepare with confidence.")
    st.write(
        "Practise role-specific interviews, choose video or text, and get "
        "clear feedback to help you improve."
    )
    st.markdown(
        "- Personalised questions based on your resume\n"
        "- Realistic video or flexible text practice\n"
        "- A practical scorecard with next steps"
    )
    st.caption("Your interview answers and scorecard stay in your browser session.")


# Show the login screen and start the dashboard after valid credentials.
def show_login_page(on_login, on_signup, on_home, on_demo):
    _show_auth_styles()
    with st.container(key="auth_page"):
        intro, form_column = st.columns([1.1, 1], gap="large", vertical_alignment="center")
        with intro:
            _show_auth_intro()
        with form_column:
            with st.container(border=True, key="auth_form_card"):
                st.header("Welcome back")
                st.caption("Sign in to continue to your interview workspace.")
                with st.form("login_form"):
                    email = st.text_input(
                        "Email address", key="login_email", max_chars=254
                    )
                    password = st.text_input(
                        "Password", type="password", key="login_password", max_chars=256
                    )
                    submitted = st.form_submit_button(
                        "Log in", type="primary", width="stretch"
                    )
                if submitted:
                    try:
                        user = authenticate(email, password)
                    except (OSError, sqlite3.Error):
                        st.error("We couldn't access your account right now. Please try again.")
                    else:
                        if user is None:
                            st.error("The email or password is incorrect.")
                        else:
                            on_login(user)
                st.write("New here?")
                if st.button("Create an account", key="login_signup", width="stretch"):
                    on_signup()
                if st.button("Try Demo", key="login_demo", width="stretch"):
                    on_demo()
                if st.button("Back to home", key="login_home", width="stretch"):
                    on_home()


# Show the signup screen and create an account before opening the dashboard.
def show_signup_page(on_signup, on_login, on_home, on_demo):
    _show_auth_styles()
    with st.container(key="auth_page"):
        intro, form_column = st.columns([1.1, 1], gap="large", vertical_alignment="center")
        with intro:
            _show_auth_intro()
        with form_column:
            with st.container(border=True, key="auth_form_card"):
                st.header("Create your account")
                st.caption("Your email and password will be used to sign in next time.")
                with st.form("signup_form"):
                    name = st.text_input("Full name", key="signup_name", max_chars=80)
                    email = st.text_input(
                        "Email address", key="signup_email", max_chars=254
                    )
                    password = st.text_input(
                        "Password", type="password", key="signup_password", max_chars=256
                    )
                    confirmation = st.text_input(
                        "Confirm password",
                        type="password",
                        key="signup_password_confirmation",
                        max_chars=256,
                    )
                    submitted = st.form_submit_button(
                        "Create account", type="primary", width="stretch"
                    )
                if submitted:
                    if password != confirmation:
                        st.error("The passwords do not match.")
                    else:
                        try:
                            created = create_account(email, name, password)
                        except ValueError as error:
                            st.error(str(error))
                        except (OSError, sqlite3.Error):
                            st.error("We couldn't save your account right now. Please try again.")
                        else:
                            if created:
                                user = {"email": email.strip().lower(), "name": name.strip()}
                                on_signup(user)
                            else:
                                st.error("An account with this email already exists. Please log in.")
                st.caption("Use at least 8 characters for your password.")
                if st.button("Already have an account? Log in", key="signup_login", width="stretch"):
                    on_login()
                if st.button("Try Demo", key="signup_demo", width="stretch"):
                    on_demo()
                if st.button("Back to home", key="signup_home", width="stretch"):
                    on_home()
