# 🤖 Smart AI Chatbot

**Intelligent AI Chatbot Web Application**

A Python-based web application designed to provide AI-powered conversations, manage chat history, and organize multiple conversations in one place.

---

## 📌 About The Project

Smart AI Chatbot is a user-friendly web application that allows users to interact with an AI assistant using Google Gemini AI.

It provides a centralized platform where users can register, log in, create new chats, view previous conversations, rename chats, and delete unwanted conversations.

---

## ✨ Key Features

### 🔐 User Authentication

- User Registration
- Secure Login
- Logout Functionality
- User-specific Access

### 📊 Dashboard Overview

- User Dashboard
- Access AI Chatbot
- View Previous Conversations
- Manage Chat History

### 🤖 AI Chatbot

- AI-Powered Chat using Google Gemini API
- Send Messages to AI Assistant
- Receive AI-Generated Responses
- Interactive Chat Interface

### 💬 Chat Management

- Create New Chats
- View Chat History
- Rename Existing Chats
- Delete Conversations
- Store Chat Conversations

### 🗄️ Database Management

- MySQL Database Integration
- Store User Information
- Store Conversations
- Maintain Chat History

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Development |
| Flask | Web Application Framework |
| HTML5 | Web Page Structure |
| CSS3 | User Interface Design |
| JavaScript | Frontend Interaction |
| MySQL | Database Management |
| Google Gemini AI | AI Chat Responses |

---

## 📂 Project Structure

```text
AI_Chatbot/
│
├── app.py
├── db.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   └── index.html
│
└── screenshots/
    ├── register.png
    ├── login.png
    ├── dashboard.png
    ├── chatbot.png
    ├── history.png
    └── delete.png
```

---

## ⚙️ Application Requirements

- Python 3.x
- Flask
- MySQL Server
- Google Gemini API Key
- HTML5
- CSS3
- JavaScript
- Required Python Dependencies

---

## ▶️ Run The Application

### 1. Clone Repository

```bash
git clone https://github.com/sarthakkale2701/AI_Chatbot.git
```

### 2. Open Project Folder

```bash
cd AI_Chatbot
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project folder.

Add your Google Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

### 7. Configure MySQL Database

- Start MySQL Server.
- Configure database connection details in `db.py`.
- Ensure the required database and tables are created.

### 8. Run The Application

```bash
python app.py
```

### 9. Open In Browser

```text
http://127.0.0.1:5000/
```

---

## 🎯 Project Objectives

- Provide an interactive AI chatting experience.
- Make AI assistance easily accessible.
- Manage multiple conversations.
- Maintain chat history.
- Provide secure user authentication.
- Store user and conversation data efficiently.

---

## 🚀 Future Enhancements

- Voice Input and Output
- Dark Mode
- File Upload Support
- Improved Mobile Responsiveness
- Advanced AI Features
- Chat Export Functionality

---

## 📸 Application Screenshots



### 1. Register Page

![Register Page](screenshots/register.png)



### 2. Login Page

![Login Page](screenshots/login.png)



### 3. Dashboard

![Dashboard](screenshots/dashboard.png)



### 4. AI Chatbot

![AI Chatbot](screenshots/chatbot.png)



### 5. Chat History

![Chat History](screenshots/history.png)



### 6. Delete Chat

![Delete Chat](screenshots/delete.png)



---

## 👨‍💻 Developer

**Sarthak Kale**

GitHub:  
https://github.com/sarthakkale2701
```


