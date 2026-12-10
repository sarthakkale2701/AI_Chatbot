🤖 Smart AI Chatbot

📌 About Project

Smart AI Chatbot is a web-based chatbot application developed using Python Flask, MySQL and Google Gemini AI. Users can register, log in and interact with an AI assistant.

✨ Features

- User Registration
- User Login and Logout
- AI Chat using Google Gemini API
- Create New Chat
- Chat History
- Rename Chat
- Delete Chat
- MySQL Database Integration
- User-Friendly Interface

🛠️ Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- MySQL
- Google Gemini AI API

---


---

📂 Project Structure

AI_Chatbot/## 📸 Project Screenshots

### 1. 📝 Register Page
![Register Page](./screenshots/register.png)

### 2. 🔐 Login Page
![Login Page](./screenshots/login.png)

### 3. 📊 Dashboard
![Dashboard](./screenshots/dashboard.png)

### 4. 🤖 AI Chatbot
![AI Chatbot](./screenshots/chatbot.png)

### 5. 💬 Chat History
![Chat History](./screenshots/history.png)

### 6. 🗑️ Delete Chat
![Delete Chat](./screenshots/delete.png)
│
├── app.py
├── db.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   └── index.html
│
├── register.png
├── login.png
├── dashboard.png
├── chatbot.png
├── history.png
└── delete.png

⚙️ Installation

Step 1: Clone Repository

git clone https://github.com/sarthakkale2701/AI_Chatbot.git

Step 2: Open Project Folder

cd AI_Chatbot

Step 3: Install Required Packages

pip install -r requirements.txt

Step 4: Configure Environment Variables

Create a ".env" file and add your Gemini API key:

GEMINI_API_KEY=your_api_key

Step 5: Configure MySQL

Configure your MySQL database connection in "db.py".

Step 6: Run Application

python app.py

Open your browser:

http://127.0.0.1:5000/

🔐 Security

- Passwords are stored using password hashing.
- API keys are stored in environment variables.
- User sessions are managed using Flask sessions.
- Sensitive files are excluded using ".gitignore".

🚀 Future Improvements

- Voice Input
- Improved Chat Interface
- Additional AI Features

---

👨‍💻 Developed By

Smart AI Chatbot Project

GitHub: https://github.com/sarthakkale2701
