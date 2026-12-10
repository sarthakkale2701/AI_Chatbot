import webbrowser
from threading import Timer
import os

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from google import genai
from db import get_connection

load_dotenv()

app = Flask(__name__)
app.secret_key = "smart_chatbot_secret_key"


# HOME PAGE
@app.route("/")
def home():
    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("index.html")


# REGISTRATION
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not name or not email or not password:
            return "Please fill all fields!"

        hashed_password = generate_password_hash(password)

        conn = None
        cursor = None

        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO users (name, email, password)
                VALUES (%s, %s, %s)
                """,
                (name, email, hashed_password)
            )

            conn.commit()
            return redirect(url_for("login"))

        except Exception:
            app.logger.exception("Registration failed")
            return "Registration failed. Please try again."

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    return render_template("register.html")


# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not email or not password:
            return "Please enter both Email and Password!"

        conn = None
        cursor = None

        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)

            cursor.execute(
                "SELECT * FROM users WHERE email = %s",
                (email,)
            )

            user = cursor.fetchone()

            if user and check_password_hash(user["password"], password):

                session["user_id"] = user["id"]
                session["user_name"] = user["name"]
                session.pop("conversation_id", None)

                return redirect(url_for("dashboard"))

            return "Invalid Email or Password!"

        except Exception:
            app.logger.exception("Login failed")
            return "Login failed. Please try again."

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        name=session["user_name"]
    )


# NEW CHAT
@app.route("/new_chat", methods=["POST"])
def new_chat():

    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO conversations (user_id, title)
            VALUES (%s, %s)
            """,
            (session["user_id"], "New Chat")
        )

        conn.commit()

        conversation_id = cursor.lastrowid
        session["conversation_id"] = conversation_id

        return jsonify({
            "success": True,
            "conversation_id": conversation_id
        })

    except Exception:
        app.logger.exception("New chat failed")
        return jsonify({"error": "Unable to create new chat"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# ALL CONVERSATIONS
@app.route("/conversations")
def conversations():

    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT id, title, created_at
            FROM conversations
            WHERE user_id = %s
            ORDER BY id DESC
            """,
            (session["user_id"],)
        )

        chats = cursor.fetchall()

        return jsonify({"conversations": chats})

    except Exception:
        app.logger.exception("Conversations loading failed")
        return jsonify({"error": "Unable to load conversations"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# OPEN PREVIOUS CHAT
@app.route("/history/<int:conversation_id>")
def conversation_history(conversation_id):

    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT id FROM conversations
            WHERE id = %s AND user_id = %s
            """,
            (conversation_id, session["user_id"])
        )

        if not cursor.fetchone():
            return jsonify({"error": "Conversation not found"}), 404

        cursor.execute(
            """
            SELECT question, answer, created_at
            FROM chat_history
            WHERE user_id = %s AND conversation_id = %s
            ORDER BY id ASC
            """,
            (session["user_id"], conversation_id)
        )

        chats = cursor.fetchall()

        session["conversation_id"] = conversation_id

        return jsonify({"history": chats})

    except Exception:
        app.logger.exception("History loading failed")
        return jsonify({"error": "Unable to load chat history"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# GEMINI AI CHATBOT
@app.route("/chat", methods=["POST"])
def chat():

    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    data = request.get_json(silent=True) or {}

    message = data.get("message", "").strip()

    conversation_id = (
        data.get("conversation_id")
        or session.get("conversation_id")
    )

    if not message:
        return jsonify({"answer": "Please enter a message."})

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key or api_key == "YOUR_API_KEY_HERE":
        return jsonify({"error": "Gemini API Key missing!"}), 500

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        if not conversation_id:

            cursor.execute(
                """
                INSERT INTO conversations (user_id, title)
                VALUES (%s, %s)
                """,
                (session["user_id"], "New Chat")
            )

            conn.commit()

            conversation_id = cursor.lastrowid
            session["conversation_id"] = conversation_id

        cursor.execute(
            """
            SELECT id FROM conversations
            WHERE id = %s AND user_id = %s
            """,
            (conversation_id, session["user_id"])
        )

        if not cursor.fetchone():
            return jsonify({"error": "Conversation not found"}), 404

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=message
        )

        answer = response.text or "Sorry, I could not generate a response."

        cursor.execute(
            """
            INSERT INTO chat_history
            (user_id, conversation_id, question, answer)
            VALUES (%s, %s, %s, %s)
            """,
            (
                session["user_id"],
                conversation_id,
                message,
                answer
            )
        )

        cursor.execute(
            """
            UPDATE conversations
            SET title = %s
            WHERE id = %s
            AND user_id = %s
            AND title = 'New Chat'
            """,
            (message[:50], conversation_id, session["user_id"])
        )

        conn.commit()

        return jsonify({
            "answer": answer,
            "conversation_id": conversation_id
        })

    except Exception as e:

        app.logger.exception("Chat request failed")

        error_text = str(e)

        if "503" in error_text or "UNAVAILABLE" in error_text:
            return jsonify({
                "error": "AI is temporarily busy. Please try again."
            }), 503

        return jsonify({
            "error": "Something went wrong. Please try again."
        }), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# OLD CHAT HISTORY
@app.route("/history")
def history():

    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT question, answer, created_at
            FROM chat_history
            WHERE user_id = %s
            ORDER BY id DESC
            """,
            (session["user_id"],)
        )

        chats = cursor.fetchall()

        return jsonify({"history": chats})

    except Exception:
        app.logger.exception("History loading failed")
        return jsonify({"error": "Unable to load chat history"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# RENAME CHAT
@app.route("/rename_chat/<int:conversation_id>", methods=["POST"])
def rename_chat(conversation_id):

    print("RENAME BUTTON CLICKED:", conversation_id)

    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    data = request.get_json(silent=True) or {}
    new_title = data.get("title", "").strip()

    if not new_title:
        return jsonify({"error": "Chat name cannot be empty"}), 400

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT id FROM conversations
            WHERE id = %s AND user_id = %s
            """,
            (conversation_id, session["user_id"])
        )

        if not cursor.fetchone():
            return jsonify({"error": "Chat not found"}), 404

        cursor.execute(
            """
            UPDATE conversations
            SET title = %s
            WHERE id = %s AND user_id = %s
            """,
            (new_title[:100], conversation_id, session["user_id"])
        )

        conn.commit()

        return jsonify({
            "success": True,
            "message": "Chat renamed successfully"
        })

    except Exception:
        if conn:
            conn.rollback()

        app.logger.exception("Rename chat failed")

        return jsonify({
            "error": "Unable to rename chat"
        }), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# DELETE CHAT
@app.route("/delete_chat/<int:conversation_id>", methods=["POST"])
def delete_chat(conversation_id):

    print("DELETE BUTTON CLICKED:", conversation_id)

    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT id FROM conversations
            WHERE id = %s AND user_id = %s
            """,
            (conversation_id, session["user_id"])
        )

        if not cursor.fetchone():
            return jsonify({"error": "Chat not found"}), 404

        cursor.execute(
            """
            DELETE FROM chat_history
            WHERE conversation_id = %s AND user_id = %s
            """,
            (conversation_id, session["user_id"])
        )

        cursor.execute(
            """
            DELETE FROM conversations
            WHERE id = %s AND user_id = %s
            """,
            (conversation_id, session["user_id"])
        )

        conn.commit()

        if session.get("conversation_id") == conversation_id:
            session.pop("conversation_id", None)

        return jsonify({
            "success": True,
            "message": "Chat deleted successfully"
        })

    except Exception:
        if conn:
            conn.rollback()

        app.logger.exception("Delete chat failed")

        return jsonify({
            "error": "Unable to delete chat"
        }), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# LOGOUT
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# TEST ROUTE
@app.route("/test")
def test():

    return "FLASK SERVER WORKING!"


# RUN APPLICATION
if __name__ == "__main__":

    print("\n========== ALL ROUTES ==========")

    for rule in app.url_map.iter_rules():
        print(rule, rule.methods)

    print("================================")

    Timer(
        1.5,
        lambda: webbrowser.open("http://127.0.0.1:5000/login")
    ).start()

    app.run(debug=True, use_reloader=False)