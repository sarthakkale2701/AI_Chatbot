# 🤖 Smart AI Chatbot

<p align="center">
  <b>An Intelligent AI Chatbot Web Application</b><br>
  Built with Python, Flask, MySQL and Google Gemini AI
</p>

---

## 📌 About The Project

Smart AI Chatbot is an intelligent web-based chatbot application developed using Python Flask, MySQL and Google Gemini AI.

This application allows users to create accounts, securely log in and communicate with an AI assistant. Users can also manage their conversations through chat history, rename and delete features.

## ✨ Key Features

- 🔐 User Registration and Login
- 🚪 Secure Logout System
- 🤖 AI-Powered Chat using Google Gemini API
- 💬 Interactive Chat Experience
- ➕ Create New Conversations
- 📚 View Chat History
- ✏️ Rename Existing Chats
- 🗑️ Delete Conversations
- 🗄️ MySQL Database Integration
- 🎨 Clean and User-Friendly Interface

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Flask | Web Framework |
| HTML5 | Page Structure |
| CSS3 | User Interface Design |
| JavaScript | Frontend Interaction |
| MySQL | Database Management |
| Google Gemini AI | AI Chat Responses |

---

## 📸 Project Screenshots

### 1. 📝 Register Page

New users can create an account.

![Register Page](./screenshots/register.png)

### 2. 🔐 Login Page

Registered users can securely access their accounts.

![Login Page](./screenshots/login.png)

### 3. 📊 Dashboard

The main dashboard provides access to chatbot features.

![Dashboard](./screenshots/dashboard.png)

### 4. 🤖 AI Chatbot

Chat with the AI assistant and get intelligent responses.

![AI Chatbot](./screenshots/chatbot.png)

### 5. 💬 Chat History

View previously created conversations.

![Chat History](./screenshots/history.png)

### 6. 🗑️ Delete Chat

Manage conversations by deleting unwanted chats.

![Delete Chat](./screenshots/delete.png)

---

## 📂 Project Structure

```text
AI_Chatbot/
│
├── app.py
├── db.py
├── requirements.txt
├── README.md
├── .gitignore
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

## ⚙️ Installation & Setup

Follow these steps to run the project on your local machine.

### Step 1: Clone the Repository

```bash
git clone https://github.com/sarthakkale2701/AI_Chatbot.git
```

### Step 2: Open Project Folder

```bash
cd AI_Chatbot
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment (Windows)

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Google Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### Step 7: Configure MySQL Database

- Install and start MySQL.
- Configure database connection details in `db.py`.
- Make sure the required database and tables are available.

### Step 8: Run the Application

```bash
python app.py
```

### Step 9: Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

Your Smart AI Chatbot application is now ready!

---

## 🔐 Security

- Passwords are protected using password hashing.
- API keys are stored in environment variables.
- User authentication is managed through Flask sessions.
- Sensitive files are excluded using `.gitignore`.

---

## 🚀 Future Enhancements

- 🎤 Voice Input and Output
- 🌙 Dark Mode
- 📱 Improved Mobile Responsiveness
- 💡 Additional AI Features
- 📎 File Upload Support

---

## 👨‍💻 Developed By

### **Sarthak Kale**

GitHub Profile:  
https://github.com/sarthakkale2701

Project Repository:  
https://github.com/sarthakkale2701/AI_Chatbot

---

<p align="center">
  ⭐ If you like this project, consider giving it a star!
  <br><br>
  Made with ❤️ by Sarthak Kale
</p>
