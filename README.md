# 🤖 Help Chatbot

A simple menu-driven customer support chatbot built with **Python, Streamlit, and JSON**.

This project was created to simulate how customer support systems guide users through common issues without requiring human intervention. Instead of using complex AI models, the chatbot follows a structured decision-tree approach, helping users quickly find answers related to login problems, order issues, and account settings.

---

## 📌 About the Project

While learning Python and Streamlit, I wanted to build something practical that demonstrated how chatbots work behind the scenes.

Most beginners jump directly into AI-powered chatbots, but many real-world support systems still rely on predefined conversation flows for common queries. This project focuses on that concept by using a nested JSON structure to create a simple and interactive help system.

The chatbot presents users with different support categories, allows them to navigate through options, and instantly displays relevant solutions.

---

## 🚀 Features

- Interactive chatbot interface built with Streamlit
- Menu-based conversation flow
- JSON-powered knowledge base
- Chat history tracking using Streamlit session state
- Nested help topics and subtopics
- Go Back functionality for easy navigation
- Start Over option to reset the conversation
- Beginner-friendly code structure

---

## 🛠️ Tech Stack

**Frontend & UI**
- Streamlit

**Backend Logic**
- Python

**Data Storage**
- JSON

---

## 📂 Project Structure

```text
Help-Chatbot/
│
├── chatbot.py        # Main Streamlit application
├── chatbot.json      # Chat flow and responses
└── README.md
```

---

## ⚙️ How It Works

The chatbot loads data from `chatbot.json` and presents users with a list of support topics.

For example:

```text
Help Topics
│
├── Login Issues
│   ├── I forgot my password
│   └── I can't log in
│
├── Order Issues
│   ├── Where is my order?
│   └── I want to cancel my order
│
└── Account Settings
    ├── How to change my email?
    └── How to delete my account?
```

When a user selects an option, the chatbot either:

- Navigates to another level in the chat flow
- Displays the corresponding solution

This creates a simple decision-tree chatbot experience.

---

## 💻 Installation

### Clone the repository

```bash
git clone https://github.com/Ayush-Sharmaaa/Help-Chatbot.git
```

### Move into the project directory

```bash
cd Help-Chatbot
```

### Install dependencies

```bash
pip install streamlit
```

### Run the application

```bash
streamlit run chatbot.py
```

---

## 📸 Demo

### Example Flow

```text
User → Login Issues

User → I forgot my password

Bot → You can reset your password by clicking
       'Forgot Password' on the login page.
```

---

## 🎯 Learning Outcomes

Building this project helped me understand:

- Streamlit fundamentals
- Session State management
- JSON data handling in Python
- Decision-tree based chatbot design
- Dynamic UI generation
- User navigation flow management

---

## 🔮 Possible Improvements

Some features I would like to add in the future:

- Search-based query handling
- Database integration
- User authentication
- AI-powered responses using OpenAI or Gemini APIs
- Better chat-style UI
- Expandable knowledge base
- Multilingual support

---

## 👨‍💻 Author

**Ayush Sharma**

M.Tech in Artificial Intelligence & Machine Learning (IIT Madras)

GitHub: https://github.com/Ayush-Sharmaaa

---

## ⭐ Support

If you found this project useful or interesting, consider giving it a star on GitHub.

Feedback, suggestions, and contributions are always welcome.
