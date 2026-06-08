# PyBot 🤖 | AI-Powered & Rule-Based Chatbot Using Python and Flask

PyBot is a modern chatbot application built using **Python**, **Flask**, **HTML**, **CSS**, and **JavaScript**. It supports both **Offline Rule-Based Responses** and **Online AI-Powered Conversations** through OpenRouter API integration.

The project was initially developed to fulfill internship requirements for building a Python chatbot and was later enhanced with additional features such as AI integration, conversation memory, profile recognition, responsive UI, and dual-mode support.

---

# 🎯 Project Objective

The objective of this project is to demonstrate the development of a chatbot using Python and Flask while implementing user interaction, response generation, frontend-backend communication, and chatbot logic.

PyBot can operate in two modes:

- **Offline Mode** – Uses a local knowledge base and keyword matching.
- **Online Mode** – Uses OpenRouter AI models for intelligent responses.

---

# ✅ Internship Requirement Features

The following features were implemented to fulfill the core internship requirements:

- Python-based chatbot application.
- Flask web framework integration.
- Accepts user input and generates responses.
- Rule-based keyword matching system.
- Structured chatbot knowledge base using Python dictionaries.
- Multiple predefined response categories.
- Offline response handling for basic user inputs such as "hello", "hi", "hii", "how are you", and "bye".
- Predefined replies such as simple greeting, status, and goodbye messages.
- Dynamic response generation using keyword matching.
- Fallback responses for unrecognized queries.
- JSON-based communication between frontend and backend.
- Organized project structure following Flask conventions.

---

# 🚀 Additional Enhancements Implemented

Beyond the internship requirements, several advanced features were added to improve functionality and user experience.

## 🤖 AI-Powered Online Mode

- OpenRouter API integration.
- GPT-4o Mini model support.
- Context-aware AI conversations.
- Intelligent response generation.
- Conversation history tracking.
- Dynamic AI-assisted interactions.

---

## 📚 Offline Knowledge Base Mode

- Local rule-based chatbot functionality.
- Works without internet access.
- Fast keyword-based response generation.
- Multiple knowledge categories.
- Randomized responses for natural conversations.

---

## 🔄 Dual Mode Support

- Online AI Mode.
- Offline Rule-Based Mode.
- Easy switching between modes.
- Offline fallback support when AI services are unavailable.

---

## 👤 Personalized Features

PyBot includes custom personalization capabilities:

- Creator recognition.
- Personal profile recognition.
- Name-based responses.
- Educational profile responses.
- Customized chatbot interactions.

Examples:

- "Who made you?"
- "What is my name?"
- "Where do I study?"

---

## 💬 Conversation Memory

- Maintains recent chat history.
- Supports context-aware conversations in AI mode.
- Stores recent user and assistant messages.
- Provides a more natural chat experience.

---

## 🎨 Modern User Interface

The frontend includes:

- Responsive design.
- Modern chat layout.
- Interactive message bubbles.
- Auto-scrolling chat window.
- Real-time messaging.
- Smooth user interactions.

---

## ⚡ User Experience Improvements

- Typing indicator animation.
- Dynamic timestamps.
- Instant message rendering.
- Enter-key message submission.
- Send button support.
- Session chat clearing option.
- Mobile-friendly design.

---

# 🧠 Chatbot Knowledge Base

PyBot contains predefined responses in the following categories:

### Greetings
Keywords:
- hello
- hi
- hii
- hey
- greetings
- good morning
- good evening

### Introduction
Keywords:
- who are you
- what is your name
- introduce yourself

### Python
Keywords:
- python
- learn python
- python programming

### Flask
Keywords:
- flask
- flask framework
- microframework

### Programming
Keywords:
- coding
- programming
- how to code
- developer

### Internship & Career
Keywords:
- internship
- career
- job
- work experience

### Thank You
Keywords:
- thank you
- thanks
- appreciate

### General Chat / Mood
Keywords:
- how are you
- how are you doing
- how r u
- are you okay

### Goodbye
Keywords:
- bye
- goodbye
- farewell

### Personal Profile
Keywords:
- what is my name
- who am i
- where do i study
- who created you

---

# 📂 Project Structure

```text
chatbot/
│
├── app.py
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

### File Description

| File | Purpose |
|--------|--------|
| app.py | Flask backend and chatbot logic |
| index.html | Chatbot frontend interface |
| style.css | User interface styling |
| script.js | Frontend interactivity and API communication |
| README.md | Project documentation |

---

# 🛠️ Technologies Used

## Backend

- Python
- Flask

## Frontend

- HTML5
- CSS3
- JavaScript

## AI Integration

- OpenRouter API
- GPT-4o Mini Model

---

# ⚙️ Installation Guide

## Step 1: Clone or Open the Project Folder

```bash
cd chatbot_project_1
```

---

## Step 2: Install Required Packages

```bash
pip install flask
pip install openai
```

---

## Step 3: Configure API Key

Store your OpenRouter API key securely using environment variables.

Example:

```bash
OPENROUTER_API_KEY=your_api_key_here
```

---

## Step 4: Run the Application

```bash
python app.py
```

---

## Step 5: Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

---

# 🔍 How the Chatbot Works

## Offline Mode

1. User sends a message.
2. Message is cleaned and normalized.
3. Keywords are matched against the knowledge base.
4. A suitable response is selected.
5. Response is returned to the user.

---

## Online AI Mode

1. User sends a message.
2. Chat history is loaded.
3. Request is sent to OpenRouter API.
4. AI generates a response.
5. Response is returned and stored in conversation history.

---

# 📈 Learning Outcomes

Through this project, the following concepts were practiced:

- Python Programming
- Flask Development
- Frontend Development
- REST-style Communication
- JSON Handling
- API Integration
- Chatbot Design
- Rule-Based Systems
- AI Integration
- Session Management
- User Interface Design
- Project Documentation

---

# 🎓 Internship Relevance

This project demonstrates practical implementation of:

- Python Development
- Flask Framework
- Chatbot Development
- API Usage
- Frontend-Backend Integration
- Problem Solving
- Software Project Structuring

It successfully fulfills the chatbot project requirements while also incorporating several advanced enhancements beyond the basic scope.

## 🌐 Deploying and Using the Chatbot Online

PyBot supports both Offline and Online AI-powered operation.

### Offline Usage

The chatbot can run entirely in Offline Mode using its built-in rule-based knowledge base. No API key or internet connection is required for this mode.

### Online AI Usage

To enable intelligent AI-powered conversations, users can configure their own AI provider API key (such as OpenRouter or any compatible AI API service supported by the application).

Steps:

1. Create an account with an AI provider (e.g., OpenRouter).
2. Generate your personal API key.
3. Store the API key securely as an environment variable.
4. Start the Flask application.
5. Enable AI Mode from the chatbot interface.

Example:

```bash
OPENROUTER_API_KEY=your_api_key_here
```

### Important Note

For security reasons, API keys are not included in this repository.

Anyone who wishes to use the chatbot's Online AI Mode must provide their own valid API key. Without an API key, the chatbot will continue to function normally in Offline Mode using its local knowledge base.

This design follows industry-standard security practices and prevents accidental exposure of private API credentials.


---

# 🛡️ License

This project is intended for educational, learning, and internship demonstration purposes.

Free to use and modify for personal and academic projects.
