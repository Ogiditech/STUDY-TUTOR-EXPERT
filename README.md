# Study Tutor Expert

**An AI study tutor chatbot** that helps learners understand any subject and work through tricky topics.

> Portfolio project, built while learning Azure OpenAI and AI agent development.

## How it works

- A simple chat page (`index.html`) sends your message to the backend
- A **FastAPI** server (`app.py`) passes the conversation to an **Azure OpenAI** model with instructions that set its role: *a patient, encouraging study tutor*
- The reply is shown in the chat window

## Tech stack

Python · FastAPI · Azure OpenAI · HTML / CSS / JavaScript

## Getting started

```bash
pip install fastapi "uvicorn[standard]" openai python-dotenv
```

Create a `.env` file with your Azure OpenAI details:

```
AZURE_ENDPOINT=
AZURE_DEPLOYMENT=
AZURE_API_KEY=
```

Then start the server and open http://localhost:8000:

```bash
uvicorn app:app --reload
```

## Author

Built by **Samuel Gideon Omurok** — [GitHub](https://github.com/Ogiditech) · [LinkedIn](https://www.linkedin.com/in/samuel-gideon-omurok-426749212)
