import os
import webbrowser
import random

def get_bot_response(message):
    message = message.lower()

    # 🔥 SYSTEM COMMANDS
    if "open chrome" in message:
        os.system("start chrome")
        return "Opening Chrome 🌐"

    elif "open notepad" in message:
        os.system("notepad")
        return "Opening Notepad 📝"

    elif "open calculator" in message:
        os.system("calc")
        return "Opening Calculator 🧮"

    elif "open vscode" in message:
        os.system("code")
        return "Opening VS Code 👨‍💻"

    elif "open youtube" in message:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube ▶️"

    elif "open google" in message:
        webbrowser.open("https://google.com")
        return "Opening Google 🔍"
    
    elif "open spotify" in message:
        webbrowser.open("open.spotify.com")
        return "Opening Spotify 🎵"

    elif "open whatsapp" in message:
        webbrowser.open("https://web.whatsapp.com")
        return "Opening WhatsApp 💬"

    elif "time" in message:
        from datetime import datetime
        return datetime.now().strftime("Current time: %H:%M:%S ⏰")

    elif "date" in message:
        from datetime import datetime
        return datetime.now().strftime("Today's date: %Y-%m-%d 📅")

    elif "search" in message:
        query = message.replace("search", "")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching for {query} 🔍"

    # 🤖 NORMAL CHAT
    responses = {
    "hello": ["Hi 👋", "Hello 😊"],
    "how are you": ["I'm doing great 😄"],
    "your name": ["I am your AI chatbot 🤖"],
    "what is python": ["Python is a programming language 🐍"],
    "what is django": ["Django is a Python web framework 🚀"],
    "who are you": ["I am your personal assistant 🤖"],
    "what can you do": ["I can chat, open apps, and help you 😎"],
    "bye": ["Goodbye 👋"],
}
    for key in responses:
        if key in message:
            return random.choice(responses[key])

    return "I’m still learning 🤖 Try asking something else!"
   