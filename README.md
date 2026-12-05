# 🤖 LangChain Projects | AI Chatbot & Movie Information Extractor

A hands-on project exploring **Generative AI, Large Language Models (LLMs), and LangChain with Python**.

This repository contains two practical applications built to understand how LLMs can be integrated into real-world applications using LangChain. From building a conversational AI chatbot to extracting structured information from unstructured text, these projects demonstrate different ways of working with LLMs.

## 🚀 Project Overview

### 1. 💬 AI Chatbot using LangChain & Streamlit

An interactive, LLM-powered chatbot built using LangChain and Groq API, with a user-friendly interface developed using Streamlit.

**Live Demo:** https://langchain-first-chatbot-6v8ckwjvsyqtwvxxk3zg9e.streamlit.app/
<img width="1366" height="664" alt="Screenshot (579)" src="https://github.com/user-attachments/assets/72eb2f75-54da-4fc8-b186-035638d2806a" />

<img width="1366" height="507" alt="Screenshot (580)" src="https://github.com/user-attachments/assets/5e692c3d-be3e-40df-aa61-eee44b8144da" />



**Features:**
- Interactive chatbot interface.
- LLM integration using LangChain and Groq API.
- Conversational AI interaction.
- Streamlit-based user interface.
- Secure API credential management using environment variables.




### 2. 🎬 Movie Information Extractor using LangChain & Pydantic

A Python-based application that extracts structured movie information from unstructured text using Mistral AI and Pydantic.

Instead of manually organizing movie details, users can provide a paragraph containing movie-related information, and the application extracts relevant details into a structured format.

**Live Demo:** https://langchain-first-chatbot-bagvd9vgrysg6uesl7ja43.streamlit.app/

<img width="1366" height="468" alt="Screenshot (583)" src="https://github.com/user-attachments/assets/ec7a32c0-9ef5-48cd-8ada-d1c555312154" />


<img width="1141" height="432" alt="Screenshot (584)" src="https://github.com/user-attachments/assets/d39627d3-e25d-43c0-8770-696ffa07772a" />

<img width="1025" height="617" alt="Screenshot (585)" src="https://github.com/user-attachments/assets/214d1c1c-648b-448a-aef8-e5afac201e74" />


**Features:**
- AI-powered movie information extraction.
- LangChain prompt templates.
- Pydantic schema for structured data validation.
- Structured output parsing using `PydanticOutputParser`.
- Optional fields for handling missing information.
- List-based fields for multiple genres and cast members.

**Extracted Information:**

| Field | Data Type | Description |
|---|---|---|
| title | str | Movie title |
| release_year | Optional[int] | Release year |
| genre | List[str] | Movie genres |
| director | Optional[str] | Director's name |
| cast | List[str] | Main cast members |
| rating | Optional[float] | Movie rating |
| summary | str | Movie summary |

## 🛠️ Tech Stack

- **Programming Language:** Python
- **LLM Framework:** LangChain
- **LLM Providers:** Groq API, Mistral AI
- **Models:** OpenAI GPT-OSS 120B (via Groq), Mistral Small
- **UI Framework:** Streamlit
- **Data Validation:** Pydantic
- **Output Parsing:** PydanticOutputParser
- **Environment Management:** python-dotenv

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd langchain-first-chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Credentials

Create a `.env` file in the project root directory and add the required API keys:

```env
GROQ_API_KEY=your_groq_api_key
MISTRAL_API_KEY=your_mistral_api_key
```

**Note:** Never upload your actual API keys or `.env` file to GitHub.

For Streamlit Cloud deployment, configure API keys through the application's Secrets settings.

### 5. Run the Applications

Run the chatbot:

```bash
streamlit run chatmodels/uichatbot.py
```

Run the Movie Information Extractor using Python:

```bash
python main.py
```

*Note: Update the commands according to your final project folder structure.*

## 🧠 Key Learning Outcomes

Through these hands-on projects, I explored:

- Understanding the fundamentals of LangChain.
- Connecting Large Language Models through APIs.
- Building conversational AI applications.
- Working with prompt templates.
- Understanding Pydantic models and data validation.
- Using structured output parsers to extract information.
- Handling optional fields and list-based data.
- Integrating backend functionality with Streamlit.
- Managing API credentials securely.
- Deploying AI-powered applications.

## 🌱 What's Next?

This is the beginning of my Generative AI journey. Moving forward, I aim to explore more advanced concepts, including:

- Prompt Engineering
- LangChain Chains and LCEL
- Conversation Memory
- Retrieval-Augmented Generation (RAG)
- Vector Databases
- AI Agents
- LLM Application Deployment

## 🙌 Acknowledgements

This project represents my hands-on learning and experimentation with Generative AI, LangChain, and LLM-powered applications.

I'm excited to keep learning, building, and exploring the possibilities of AI! 🚀
