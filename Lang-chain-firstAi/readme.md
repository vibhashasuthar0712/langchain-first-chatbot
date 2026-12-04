# 🤖 LangChain First Chatbot

My first hands-on project exploring **Generative AI with LangChain and Python**.

This project is part of my journey into Generative AI, where I experimented with building an LLM-powered chatbot and creating a simple, interactive user interface using Streamlit.

## ✨ Project Overview

LIVE DEMO : https://langchain-first-chatbot-6v8ckwjvsyqtwvxxk3zg9e.streamlit.app/

<img width="1366" height="768" alt="Screenshot (578)" src="https://github.com/user-attachments/assets/3244c7c9-b6e8-4bd0-ab64-ce4d34e3fc6d" />

<img width="1366" height="768" alt="Screenshot (580)" src="https://github.com/user-attachments/assets/68a97bdf-0aef-45f1-8e33-3e87d43d4650" />



The goal of this project is to understand how LangChain works with Large Language Models (LLMs) and how we can use it to build conversational AI applications.

Along with the chatbot functionality, I also explored creating a clean and user-friendly UI to make the interaction more engaging.

## 🚀 Features

- Interactive chatbot interface
- LLM integration using LangChain
- Conversational interaction
- Streamlit-based user interface
- Environment variable management for API credentials

## 🛠️ Tech Stack

- Python
- LangChain
- Streamlit
- Groq API
- Large Language Models (LLMs)
- python-dotenv

## 📁 Project Structure

```text
langchain-first-chatbot/
│
├── chatmodels/
│   └── uichatbot.py
│
├── .env
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

*Note: Update the project structure according to your final repository files.*

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd langchain-first-chatbot
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

### 5. Run the application

```bash
streamlit run chatmodels/uichatbot.py
```

## 🎯 Learning Outcomes

Through this project, I explored:

- The basics of LangChain.
- Connecting an LLM through an API.
- Building a conversational chatbot.
- Integrating backend functionality with a Streamlit UI.
- Managing API credentials securely.

## 🌱 What's Next?

This is just the beginning of my Generative AI journey. I look forward to exploring more advanced LangChain concepts, prompt engineering, memory, RAG, and other LLM-powered applications.

## 🙌 Acknowledgements

Special thanks to **Sheryians AI** and **Akarsh Vyas** for their educational content and guidance that helped me get started with Generative AI.

---

**Learning by building, one project at a time!** 🚀

