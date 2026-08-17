<p align="center">
  <img src="./AI FAQ.png" width="100%" alt="AI FAQ Chatbot Banner">
</p>

<h1 align="center">🤖 AI FAQ Chatbot</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-Framework-red?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/NLP-TF--IDF-orange?style=for-the-badge" alt="NLP">
  <img src="https://img.shields.io/badge/Scikit--learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-learn">
  <img src="https://img.shields.io/badge/FAQ-100%2B-purple?style=for-the-badge" alt="FAQ">
</p>

<p align="center">
  <b>🤖 An intelligent AI FAQ chatbot that finds relevant answers using Natural Language Processing, TF-IDF and Cosine Similarity.</b>
</p>

<p align="center">
  Built with Python, NLP, Scikit-learn and Streamlit.
</p>

<p align="center">
  <a href="https://ai-faq-chatbot-haabuazmzxqkml2vs2hqgp.streamlit.app/">
    🚀 <b>View Live Demo</b>
  </a>
</p>

---

## 📌 About The Project

**AI FAQ Chatbot** is an intelligent web-based question-answering application developed using **Python, Natural Language Processing (NLP), Scikit-learn and Streamlit**.

The chatbot is designed to answer frequently asked questions related to **Artificial Intelligence, Machine Learning, Python, NLP, Deep Learning, Computer Vision, Generative AI, Streamlit and other technology topics**.

The system uses a predefined **FAQ Knowledge Base** and **TF-IDF Vectorization with Cosine Similarity** to find the most relevant answer for a user's question.

The application contains **100+ FAQs** and provides an interactive chat interface with a match confidence score.

---

## ✨ Key Features

### 🤖 AI-Powered FAQ Chatbot

Answers questions related to:

* 🤖 Artificial Intelligence
* 🧠 Machine Learning
* 🐍 Python
* 💬 Natural Language Processing
* 🧠 Deep Learning
* 👁️ Computer Vision
* ✨ Generative AI
* 🎈 Streamlit
* 📊 Data and technology concepts

### 📚 FAQ Knowledge Base

Uses a structured FAQ dataset containing:

* Questions
* Answers
* Multiple question variations
* 100+ FAQ entries

### 🧠 TF-IDF Vectorization

The chatbot converts FAQ questions into numerical vectors using **TF-IDF (Term Frequency-Inverse Document Frequency)**.

### 🔍 Cosine Similarity

Cosine Similarity compares the user's question with the FAQ questions and identifies the most relevant match.

Example:

```text
User: What is artificial intelligence?

Best Match: What is AI?

🎯 Relevant Answer
```

### 📊 Match Confidence

The application displays a similarity-based confidence score for the selected FAQ.

Example:

```text
🔍 Match Confidence: 87.45%
```

### 💬 Interactive Chat

Users can communicate with the chatbot through an easy-to-use Streamlit chat interface.

### 📋 FAQ Table

Users can open:

```text
📋 View All Available FAQs
```

to explore the complete FAQ knowledge base.

### 🗑️ Clear Chat

A clear chat button allows users to remove the current conversation history.

### ❓ Unknown Query Handling

If the similarity score is below the defined threshold, the chatbot provides a polite fallback response instead of returning an unrelated answer.

---

## 🛠️ Technologies Used

| Technology                   | Purpose                     |
| ---------------------------- | --------------------------- |
| 🐍 Python                    | Application Development     |
| 🎈 Streamlit                 | Web Application Interface   |
| 🧠 Scikit-learn              | NLP & Similarity Processing |
| 📊 Pandas                    | FAQ Data Handling           |
| 🔍 TF-IDF                    | Text Vectorization          |
| 📐 Cosine Similarity         | Question Matching           |
| 📄 JSON                      | FAQ Knowledge Base          |
| 🐙 GitHub                    | Version Control             |
| ☁️ Streamlit Community Cloud | Deployment                  |

---

## 🧠 AI / NLP Techniques

This project demonstrates practical use of:

* Natural Language Processing
* Text Preprocessing
* TF-IDF Vectorization
* Cosine Similarity
* FAQ Retrieval
* Text Similarity
* Confidence Scoring
* Similarity Thresholding

### 🔄 How The Chatbot Works

```text
                 👤 User
                    │
                    ↓
             💬 User Question
                    │
                    ↓
            🧹 Text Preprocessing
                    │
                    ↓
             🧠 TF-IDF Vectorizer
                    │
                    ↓
           📐 Cosine Similarity
                    │
                    ↓
             🔍 Best FAQ Match
                    │
             ┌──────┴──────┐
             │             │
          🎯 Match       ❓ No Match
             │             │
             ↓             ↓
       💬 FAQ Answer    ⚠️ Fallback
             │
             ↓
       📊 Confidence Score
             │
             ↓
             👤 User
```

---

## 📂 Project Structure

```text
AI-FAQ-Chatbot/
│
├── app.py
├── faq_data.json
├── requirements.txt
├── AI FAQ.png
└── README.md
```

### 📄 `app.py`

Main Streamlit application containing:

* Chat interface
* User input
* FAQ matching
* TF-IDF processing
* Cosine Similarity
* Confidence display
* Chat history
* FAQ table

### 📄 `faq_data.json`

Contains the FAQ knowledge base with questions and corresponding answers.

### 📄 `requirements.txt`

Contains the Python packages required to run the application.

### 📄 `AI FAQ.png`

Project banner used in the GitHub README.

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Tehmina124/AI-FAQ-Chatbot.git
```

### 2️⃣ Open the Project Folder

```bash
cd AI-FAQ-Chatbot
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application

```bash
python -m streamlit run app.py
```

### 5️⃣ Open in Browser

Streamlit will provide a local URL, normally:

```text
http://localhost:8501
```

---

## 🌐 Live Demo

🚀 **Try the deployed AI FAQ Chatbot:**

https://ai-faq-chatbot-haabuazmzxqkml2vs2hqgp.streamlit.app/

The chatbot is deployed using **Streamlit Community Cloud** and can be accessed directly through a web browser.

---

## ☁️ Deployment

The project deployment workflow is:

```text
Python Development
        ↓
NLP FAQ Chatbot
        ↓
Streamlit Application
        ↓
GitHub Repository
        ↓
Streamlit Community Cloud
        ↓
🌐 Live AI FAQ Chatbot
```

---

## 🎯 Project Objectives

The main objectives of this project were:

* Build an AI-powered FAQ chatbot.
* Create a structured FAQ knowledge base.
* Implement Natural Language Processing.
* Apply TF-IDF Vectorization.
* Implement Cosine Similarity.
* Find the most relevant FAQ automatically.
* Display similarity-based confidence.
* Handle unknown questions gracefully.
* Build an interactive web interface.
* Deploy the application online.
* Practice GitHub project management.

---

## 💡 What I Learned

Through this project, I gained practical experience in:

* 🐍 Python programming
* 🧠 Natural Language Processing
* 🔍 TF-IDF Vectorization
* 📐 Cosine Similarity
* 🤖 FAQ chatbot development
* 📊 Confidence scoring
* 🗂️ JSON-based data handling
* 🎈 Streamlit application development
* 🐙 GitHub repository management
* ☁️ Streamlit deployment
* 🛠️ Debugging and testing

This project helped me understand how **NLP and machine learning techniques can be converted into a practical AI application**.

---

## 🔮 Future Improvements

Future versions can include:

* 🤖 LLM-powered responses
* 🧠 Context-aware conversations
* 📚 Larger FAQ knowledge base
* 🌍 Multi-language support
* 🎤 Voice input
* 🔊 Text-to-Speech
* 📊 Advanced analytics dashboard
* 👤 User authentication
* 💾 Persistent conversation storage
* 🔐 Secure API integration
* 🧠 Semantic embeddings
* 🔎 Vector database integration
* 💬 RAG-based question answering

---

## 🧪 Example Questions

Users can ask questions such as:

```text
What is artificial intelligence?
```

```text
What is machine learning?
```

```text
What is NLP?
```

```text
What is Python?
```

```text
What is deep learning?
```

```text
What is computer vision?
```

```text
What is generative AI?
```

```text
What is Streamlit?
```

The chatbot analyzes the question, compares it with the FAQ knowledge base and returns the most relevant answer.

---

## 🎓 Internship Project

🚀 **CodeAlpha Internship**

**Task:** AI Task 2 — FAQ Chatbot
**Domain:** Artificial Intelligence & Python

This project provided practical experience in **Python, NLP, machine learning, chatbot development and Streamlit application development**.

---

## 👩‍💻 About Me

### Tehmina Anwar

**BSAI Student | AI & Machine Learning Enthusiast | Python Developer**

I am a Bachelor of Science in Artificial Intelligence student interested in building practical AI and Machine Learning applications.

### Areas of Interest

* 🤖 Artificial Intelligence
* 🧠 Machine Learning
* ✨ Generative AI
* 🗣️ Natural Language Processing
* 👁️ Computer Vision
* 🐍 Python Development
* 📚 RAG & LLM Applications

---

## 🔗 Connect With Me

### 💻 GitHub

https://github.com/Tehmina124

### 🔗 LinkedIn

https://www.linkedin.com/in/tehmina-anwar-77b8a8414/

### 🌐 Portfolio

https://tehmina-portfolio-five.vercel.app/

---

## ⭐ Support

If you found this project useful or interesting, please consider giving the repository a ⭐ **Star** on GitHub.

---

<p align="center">
  <b>Built with ❤️ using Python, NLP, Scikit-learn and Streamlit</b>
</p>

<p align="center">
  © 2026 Tehmina Anwar | AI FAQ Chatbot
</p>
