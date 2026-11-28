
import streamlit as st
import requests

st.set_page_config(
    page_title="Operation Crack Login",
    page_icon="🔐",
    layout="centered",
    initial_sidebar_state="collapsed"
)

API_URL = "http://127.0.0.1:5000"

if "backend_session" not in st.session_state:
    st.session_state.backend_session = requests.Session()

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

st.markdown("""
<style>
.stApp {
    background-color: #080d12;
    color: #ffffff;
}
h1 {
    color: #00ff88 !important;
    text-align: center;
}
div.stButton > button {
    background-color: #00cc77;
    color: black;
    width: 100%;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h1>🔐 OPERATION<br>CRACK THE LOGIN</h1>",
    unsafe_allow_html=True
)

st.caption("Cybersecurity Capture The Flag Challenge")
st.divider()

if not st.session_state.authenticated:

    st.subheader("🎯 Target Authentication")

    st.write("Discover the credentials in your authorized CTF lab.")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("LOGIN"):

        if not username or not password:
            st.warning("Enter both fields.")

        else:
            try:
                response = st.session_state.backend_session.post(
                    f"{API_URL}/login",
                    data={
                        "username": username,
                        "password": password
                    },
                    timeout=5
                )

                if response.status_code == 200:
                    st.session_state.authenticated = True
                    st.rerun()

                elif response.status_code == 401:
                    st.error("Authentication failed.")

                else:
                    st.error("Backend configuration error.")

            except requests.RequestException:
                st.error("Cannot connect to Flask backend.")

else:

    st.success("ACCESS GRANTED!")
    st.subheader("🏆 Mission Completed")

    try:
        response = st.session_state.backend_session.get(
            f"{API_URL}/flag",
            timeout=5
        )

        if response.status_code == 200:
            flag = response.json().get("flag")
            st.code(flag, language="text")
            st.success("Flag successfully recovered!")
        else:
            st.error("Flag could not be retrieved.")

    except requests.RequestException:
        st.error("Backend connection failed.")

    if st.button("LOGOUT"):
        st.session_state.backend_session = requests.Session()
        st.session_state.authenticated = False
        st.rerun()

st.divider()
st.caption("Operation Crack Login | Authorized CTF Lab")

