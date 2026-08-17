import streamlit as st
import json
import re
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI FAQ Chatbot | Tehmina Anwar",
    page_icon="🤖",
    layout="centered"
)


# =====================================================
# LOAD FAQ DATA
# =====================================================

@st.cache_data
def load_faqs():

    with open("faq_data.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    return data


faq_data = load_faqs()


# =====================================================
# TEXT PREPROCESSING
# =====================================================

def preprocess_text(text):

    text = text.lower()

    text = re.sub(
        r"[^a-zA-Z0-9\s]",
        "",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    return text


# =====================================================
# PREPARE QUESTIONS
# =====================================================

questions = [
    preprocess_text(item["question"])
    for item in faq_data
]


# =====================================================
# TF-IDF MODEL
# =====================================================

vectorizer = TfidfVectorizer(
    stop_words="english"
)

question_vectors = vectorizer.fit_transform(
    questions
)


# =====================================================
# FIND BEST FAQ
# =====================================================

def get_best_answer(user_question):

    cleaned_question = preprocess_text(
        user_question
    )

    if not cleaned_question:
        return (
            "Please enter a question.",
            0
        )

    user_vector = vectorizer.transform(
        [cleaned_question]
    )

    similarity_scores = cosine_similarity(
        user_vector,
        question_vectors
    )[0]

    best_index = similarity_scores.argmax()

    best_score = similarity_scores[best_index]

    if best_score < 0.15:

        return (
            "Sorry, I couldn't find a relevant answer. "
            "Please try asking your question in a different way.",
            best_score
        )

    answer = faq_data[best_index]["answer"]

    return answer, best_score


# =====================================================
# SESSION STATE
# =====================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# =====================================================
# MAIN HEADER
# =====================================================

st.markdown(
    """
    <div style="text-align:center; padding:10px 0 5px 0;">
        <h1>🤖 AI FAQ Chatbot</h1>
        <h4>Intelligent Question Answering System</h4>
        <p>
            <b>Developed by Tehmina Anwar</b>
        </p>
        <p>
            CodeAlpha Internship • AI Task 2
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.info(
    "💬 Ask questions about Artificial Intelligence, "
    "Machine Learning, Python, NLP, Deep Learning and related topics."
)

st.divider()


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.header("📚 FAQ Information")

    st.metric(
        "Total FAQs",
        len(faq_data)
    )

    st.write(
        "This chatbot uses **TF-IDF** and "
        "**Cosine Similarity** to find the most "
        "relevant answer."
    )

    st.divider()

    st.subheader("💡 Example Questions")

    examples = [
        "What is artificial intelligence?",
        "What is machine learning?",
        "What is NLP?",
        "What is Python?",
        "What is a chatbot?",
        "What is deep learning?",
        "What is computer vision?",
        "What is TensorFlow?",
        "What is generative AI?",
        "What is Streamlit?"
    ]

    for example in examples:
        st.write(f"• {example}")

    st.divider()

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()


# =====================================================
# DISPLAY CHAT HISTORY
# =====================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.write(
            message["content"]
        )


# =====================================================
# USER INPUT
# =====================================================

user_question = st.chat_input(
    "Ask your AI question here..."
)


if user_question:

    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):

        st.write(user_question)

    # Generate answer
    answer, score = get_best_answer(
        user_question
    )

    # Add bot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):

        st.write(answer)

        if score > 0:

            st.caption(
                f"🔍 Match Confidence: "
                f"{score * 100:.2f}%"
            )


# =====================================================
# FAQ TABLE
# =====================================================

st.divider()

with st.expander(
    "📋 View All Available FAQs"
):

    faq_table = pd.DataFrame(
        faq_data
    )

    st.dataframe(
        faq_table,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# PROJECT INFORMATION
# =====================================================

st.divider()

st.subheader("📌 Project Information")

col1, col2 = st.columns(2)

with col1:

    st.write("**👩‍💻 Developer**")
    st.write("Tehmina Anwar")

    st.write("**🎓 Internship**")
    st.write("CodeAlpha Internship")

with col2:

    st.write("**🤖 Task**")
    st.write("AI Task 2 — FAQ Chatbot")

    st.write("**🧠 Technology**")
    st.write("Python • Streamlit • TF-IDF")


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;">
        <p>🚀 <b>CodeAlpha Internship | AI Task 2</b></p>
        <p>Developed with ❤️ by <b>Tehmina Anwar</b></p>
        <p>🤖 AI FAQ Chatbot • TF-IDF • Cosine Similarity</p>
    </div>
    """,
    unsafe_allow_html=True
)