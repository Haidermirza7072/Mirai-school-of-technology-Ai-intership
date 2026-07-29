# ⭐ Assignment 2

**AI Multiverse – Multi Personality Chat Application**

This project demonstrates the integration of **Google Gemini AI** with **Streamlit** to create an engaging conversational application where users can interact with different AI personalities in real time.

---

## ✨ Features

- 🤖 Chat with multiple AI personalities
- 🧠 Powered by Google Gemini 2.5 Flash
- 💬 Interactive chat interface
- 📝 Conversation history using Streamlit Session State
- 🧹 Clear conversation with one click
- 🎭 Multiple unique personalities
- ⚡ Fast and responsive UI

---

## 🎭 Available Personalities

- 🟢 Master Yoda
- 🔴 Deadpool
- 🏴‍☠️ Captain Jack Sparrow
- 🎤 Stand-up Comedian
- 🕵️ Sherlock Holmes

Each personality responds in its own unique style.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Streamlit | Frontend UI |
| Google Gemini API | AI Response Generation |
| python-dotenv | Environment Variable Management |

---

## 📂 Project Structure

```text
Assignment2/
│
├── app.py
├── README.md
└── output.png
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone <your-repository-link>
```

Move into the project folder

```bash
cd Assignment2
```

Install dependencies

```bash
pip install streamlit google-genai python-dotenv
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root and add your Gemini API key.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 📸 Application Preview

![AI Multiverse](output.png)

---

## 💡 How It Works

1. Select an AI personality.
2. Type your message.
3. The prompt is sent to Google Gemini.
4. Gemini responds while staying in character.
5. Conversation history is stored using Streamlit Session State.
6. Use **Clear Conversation** to start a fresh chat.

---

## 📌 Key Concepts Used

- Streamlit Components
- Sidebar
- Session State
- Chat Interface
- Prompt Engineering
- Google Gemini API
- Environment Variables
- Error Handling

---

## 👨‍💻 Author

**Haider Mirza**

Virtual Summer Internship 2026  
MirAI School of Technology

---

