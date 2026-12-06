# 🎬 Movie Information Extractor using LangChain & Pydantic

## 📌 Project Overview

The **Movie Information Extractor** is a Python-based application that uses LangChain and Mistral AI to extract structured movie information from a given paragraph.

Instead of manually searching for movie details, users can provide a paragraph containing movie-related information, and the application automatically extracts important details into a structured format using Pydantic.

This project demonstrates how Large Language Models (LLMs) can be combined with structured output parsing to convert unstructured text into organized and validated data.

# LIVE DEMO:
LINK:https://langchain-first-chatbot-bagvd9vgrysg6uesl7ja43.streamlit.app/

<img width="1366" height="468" alt="Screenshot (583)" src="https://github.com/user-attachments/assets/c7192485-ce7f-4ac2-b1e2-b89ad200c68d" />

<img width="1141" height="432" alt="Screenshot (584)" src="https://github.com/user-attachments/assets/4298ea7e-aea9-40db-bc88-992f259cd52f" />

<img width="1025" height="617" alt="Screenshot (585)" src="https://github.com/user-attachments/assets/6faa8101-aae7-4b7c-ab87-a98402876901" />


## 🚀 Features

- **AI-Powered Extraction:** Uses Mistral AI to understand movie-related paragraphs.
- **LangChain Integration:** Uses LangChain's prompt templates to structure interactions with the LLM.
- **Pydantic Validation:** Defines a structured schema for movie information.
- **Structured Output Parsing:** Converts the LLM response into a validated Pydantic object.
- **Optional Fields:** Handles movie details that may not be available.
- **List-Based Fields:** Supports multiple genres and cast members.

## 🛠️ Technologies Used

- Python
- LangChain
- Mistral AI
- Pydantic
- python-dotenv

## 📂 Project Structure

```text
Movie-Information-Extractor/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

## 📋 Extracted Information

The application extracts the following movie details:

| Field | Data Type | Description |
|---|---|---|
| title | str | Movie title |
| release_year | Optional[int] | Movie release year |
| genre | List[str] | Movie genres |
| director | Optional[str] | Director's name |
| cast | List[str] | Main cast members |
| rating | Optional[float] | Movie rating |
| summary | str | Movie summary |

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Movie-Information-Extractor
```

### 2. Install Dependencies

```bash
pip install langchain langchain-core langchain-mistralai pydantic python-dotenv
```

### 3. Configure API Key

Create a `.env` file in the project directory and add your Mistral API key:

```env
MISTRAL_API_KEY=your_api_key_here
```

**Note:** Never upload your `.env` file or expose your API key on GitHub.

### 4. Run the Application

```bash
python main.py
```

## 💻 How It Works

1. **Load Environment Variables:** `load_dotenv()` loads the API key from the `.env` file.
2. **Initialize Mistral Model:** `ChatMistralAI` connects the application to the Mistral Small model.
3. **Define Pydantic Schema:** The `Movie` class defines the expected structure and data types.
4. **Create Output Parser:** `PydanticOutputParser` prepares instructions for the LLM and validates its response
