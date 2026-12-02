
import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import (
    AIMessage,
    SystemMessage,
    HumanMessage
)
from langchain_groq import ChatGroq

load_dotenv()

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Boat Chat",
    page_icon="⛵",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* GLOBAL */

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #171717 !important;
    color: #E5E5E5 !important;
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HIDE DEFAULT STREAMLIT ELEMENTS */

#MainMenu, footer, header {
    visibility: hidden;
}

/* HEADER */

.chat-header {
    text-align: center;
    padding: 28px 20px 22px;
    margin-bottom: 25px;
    border-bottom: 1px solid #303030;
}

.chat-logo {
    font-size: 32px;
    margin-bottom: 12px;
}

.chat-header h1 {
    color: #F5F5F5 !important;
    font-size: 29px;
    font-weight: 700;
    letter-spacing: -1px;
    margin: 0;
}

.chat-header p {
    color: #929292 !important;
    font-size: 13px;
    margin-top: 9px;
}

.online-status {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    color: #B5B5B5;
    font-size: 11px;
    margin-top: 13px;
    background: #252525;
    padding: 7px 13px;
    border: 1px solid #383838;
    border-radius: 30px;
}

.status-dot {
    color: #A3D9A5;
    font-size: 9px;
}

/* NEW CHAT BUTTON */

div.stButton > button {
    background: #252525 !important;
    color: #D5D5D5 !important;
    border: 1px solid #393939 !important;
    border-radius: 10px;
    font-size: 12px;
    padding: 7px 15px;
    transition: all 0.2s ease;
}

div.stButton > button:hover {
    background: #353535 !important;
    border-color: #656565 !important;
    color: #FFFFFF !important;
}

/* CAPTION */

[data-testid="stCaptionContainer"] {
    color: #888888 !important;
}

/* CHAT MESSAGES */

[data-testid="stChatMessage"] {
    border-radius: 17px;
    padding: 14px 17px;
    margin-bottom: 12px;
    border: 1px solid #343434;
    box-shadow: none !important;
}

[data-testid="stChatMessage"]:has(
    [data-testid="stChatMessageAvatarUser"]
) {
    background: #292929 !important;
}

[data-testid="stChatMessage"]:has(
    [data-testid="stChatMessageAvatarAssistant"]
) {
    background: #1D1D1D !important;
    border-color: #303030 !important;
}

[data-testid="stChatMessage"] p {
    color: #E4E4E4 !important;
    font-size: 14px;
    line-height: 1.75;
}

[data-testid="stChatMessage"] strong {
    color: #FFFFFF !important;
}

/* --------------------------------------------------
   CHAT INPUT - CLEAN DARK DESIGN
-------------------------------------------------- */

[data-testid="stChatInput"] {
    background: #262626 !important;
    border: 1px solid #444444 !important;
    border-radius: 16px !important;
    box-shadow: none !important;
    outline: none !important;
}

/* Remove inner wrapper borders and backgrounds */

[data-testid="stChatInput"] > div {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    outline: none !important;
}

/* Text area */

[data-testid="stChatInput"] textarea,
[data-testid="stChatInput"] textarea:focus,
[data-testid="stChatInput"] textarea:hover {
    background: transparent !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    caret-color: #FFFFFF !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}

/* Placeholder */

[data-testid="stChatInput"] textarea::placeholder {
    color: #999999 !important;
    -webkit-text-fill-color: #999999 !important;
    opacity: 1 !important;
}

/* Focus state */

[data-testid="stChatInput"]:focus-within {
    border: 1px solid #777777 !important;
    background: #262626 !important;
    box-shadow: none !important;
    outline: none !important;
}

/* Send button */

[data-testid="stChatInput"] button {
    color: #FFFFFF !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

[data-testid="stChatInput"] button:hover {
    color: #CCCCCC !important;
    background: transparent !important;
}

/* EMPTY STATE */

.empty-state {
    text-align: center;
    padding: 65px 20px 55px;
}

.empty-icon {
    font-size: 40px;
    margin-bottom: 16px;
}

.empty-state h3 {
    color: #F0F0F0 !important;
    font-size: 20px;
    font-weight: 600;
    margin-bottom: 8px;
}

.empty-state p {
    color: #888888 !important;
    font-size: 13px;
}

/* SPINNER */

.stSpinner > div {
    border-top-color: #E5E5E5 !important;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #666666;
    font-size: 11px;
    padding: 28px 0 5px;
}



/* FIX AI RESPONSE TEXT COLORS */

/* Normal text */
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    color: #F0F0F0 !important;
}

/* Headings */
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] h4 {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* Bold text */
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] b {
    color: #FFFFFF !important;
}

/* Table text */
[data-testid="stChatMessage"] table,
[data-testid="stChatMessage"] th,
[data-testid="stChatMessage"] td {
    color: #F0F0F0 !important;
    border-color: #555555 !important;
}

/* Table header */
[data-testid="stChatMessage"] th {
    color: #FFFFFF !important;
    background-color: #303030 !important;
}

/* Horizontal line */
[data-testid="stChatMessage"] hr {
    border-color: #555555 !important;
}

/* Markdown links */
[data-testid="stChatMessage"] a {
    color: #9CCBFF !important;
}

/* Numbered and bullet lists */
[data-testid="stChatMessage"] ul,
[data-testid="stChatMessage"] ol {
    color: #F0F0F0 !important;
}

/* Inline code */
[data-testid="stChatMessage"] code {
    color: #FFFFFF !important;
    background-color: #353535 !important;
}


</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# MODEL
# --------------------------------------------------

@st.cache_resource
def get_model():

    return ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.9
    )


model = get_model()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = [
        SystemMessage(
            content=(
                "You are a intelligent AI assistant. "
                "Be friendly, helpful and humorous."
            )
        )
    ]


if "ended" not in st.session_state:

    st.session_state.ended = False


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="chat-header">
    <div class="chat-logo">⛵</div>
    <h1>Boat Chat</h1>
    <p>A simple space for interesting conversations.</p>
    <div class="online-status">
        <span class="status-dot">●</span>
        AI Assistant Online
    </div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# NEW CHAT BUTTON
# --------------------------------------------------

col1, col2 = st.columns([4, 1])

with col1:

    st.caption("YOUR PERSONAL AI COMPANION")


with col2:

    if st.button("＋ New Chat", use_container_width=True):

        st.session_state.messages = [
            SystemMessage(
                content=(
                    "You are a funny AI assistant. "
                    "Be friendly, helpful and humorous."
                )
            )
        ]

        st.session_state.ended = False

        st.rerun()


# --------------------------------------------------
# CHAT HISTORY
# --------------------------------------------------

history = [
    msg for msg in st.session_state.messages
    if not isinstance(msg, SystemMessage)
]


# EMPTY STATE

if not history and not st.session_state.ended:

   st.markdown("""
<div class="empty-state">
    <div class="empty-icon">⛵</div>
    <h3>Where shall we begin?</h3>
    <p>Ask a question, share an idea, or just say hello.</p>
</div>
""", unsafe_allow_html=True)

# DISPLAY PREVIOUS MESSAGES

for msg in history:

    if isinstance(msg, HumanMessage):

        with st.chat_message("user", avatar="🧑"):

            st.markdown(msg.content)

    elif isinstance(msg, AIMessage):

        with st.chat_message("assistant", avatar="⛵"):

            st.markdown(msg.content)


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

if st.session_state.ended:

    with st.chat_message("assistant", avatar="⛵"):

        st.markdown("**Boat:** Goodbye! See you again. 👋")

    st.chat_input(
        "Conversation ended.",
        disabled=True
    )

else:

    prompt = st.chat_input("Message Boat Chat...")

    if prompt:

        # EXIT CONDITION

        if prompt.strip() == "0":

            st.session_state.ended = True

            st.rerun()

        # SAVE USER MESSAGE

        st.session_state.messages.append(
            HumanMessage(content=prompt)
        )

        with st.chat_message("user", avatar="🧑"):

            st.markdown(prompt)

        # GENERATE AI RESPONSE

        with st.chat_message("assistant", avatar="⛵"):

            with st.spinner("Thinking..."):

                try:

                    response = model.invoke(
                        st.session_state.messages
                    )

                    st.markdown(response.content)

                    st.session_state.messages.append(
                        AIMessage(content=response.content)
                    )

                except Exception as e:

                    st.error(f"Something went wrong: {e}")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    Made with care · Powered by Groq AI
</div>
""", unsafe_allow_html=True)
