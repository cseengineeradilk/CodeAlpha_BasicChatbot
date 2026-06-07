import re
import os
import random
from openai import OpenAI
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    print("ERROR: OPENROUTER_API_KEY is not set. Please set the environment variable before starting the app.")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY or ""
)

USE_AI = True

chat_history = []

# Define the chatbot persona using system instructions
SYSTEM_INSTRUCTION = (
    "You are PyBot, a friendly and highly intelligent AI programming assistant. "
    "Your personality is warm, enthusiastic, and beginner-friendly. "
    "You help people learn coding, Python, Flask, web development, and secure internships. "
    "Keep your answers helpful, highly structured, relatively concise, and nicely formatted in markdown. "
    "Always maintain your persona as PyBot, a chatbot created using Python and Flask."
)

# A structured dictionary containing our chatbot's local knowledge base.
# This acts as our robust offline fallback database.
CHATBOT_KNOWLEDGE = {
    "greetings": {
        "keywords": ["hello", "hi", "hii", "hey", "good morning", "good evening", "good afternoon", "greetings", "yo", "sup"],
        "responses": [
            "Hello! I am PyBot, your programming assistant. How can I help you today? 😊",
            "Hi there! Great to connect with you. What can I do for you today? 🚀",
            "Hey! Hope you are having a wonderful day. Ask me anything about programming!"
        ]
    },
    "introduction": {
        "keywords": ["who are you", "what is your name", "your name", "what are you", "tell me about yourself", "introduce yourself"],
        "responses": [
            "I am PyBot, a friendly and interactive chatbot built using Python and Flask! I'm designed to help beginners learn the ropes of programming, Python, and web frameworks. 🤖",
            "My name is PyBot! I'm a lightweight rule-based chatbot designed to showcase how simple and powerful Python web development can be."
        ]
    },
    "personal_profile": {
        "keywords": ["adil khan", "my name is adil khan", "i am adil khan", "what is my name", "whats my name", "who am i", "my name", "do you know my name", "what is my full name", "what is my name?", "do you know my name?", "mera naam kya hai", "main kaun hu", "kaun hu main", "i made you", "who made you", "who created you", "who built you", "who is your creator", "aapko kisne banaya", "aap kisne banaya", "you were made by me", "you were created by me", "main ne tumhe banaya", "tumhe banaya", "main ne banaya", "b.tech 2nd year", "second year", "maulana azad", "college of engineering and technology", "neora", "patna", "where do i study", "which college", "what year am i", "which year", "b.tech student", "my college"],
        "responses": [
                   "You are Adil Khan, a B.Tech 2nd year student at Maulana Azad College of Engineering and Technology in Neora, Patna. It's great to meet you! 🎓",
            "Hello Adil! I know you are studying B.Tech in your second year at Maulana Azad College of Engineering and Technology, Neora, Patna. How can I support your coding journey today?",
            "Yes, Adil Khan is a B.Tech 2nd year student from Maulana Azad College of Engineering and Technology, Neora, Patna. I can help answer programming and college-related questions.",
            "You study in the second year of B.Tech at Maulana Azad College of Engineering and Technology, Neora, Patna. I can also help with Python, Flask, and project guidance.",
            "I was created by you, Adil Khan. You are the maker of this chatbot, and this project belongs to you."
        ]
    },
    "python": {
        "keywords": ["python", "what is python", "why python", "python programming", "tell me about python", "learn python"],
        "responses": [
            "Python is a high-level, interpreted programming language known for its incredible readability and clean syntax. It is widely used in web development, artificial intelligence, data science, automation, and more! 🐍",
            "Python is a beginner-friendly language created by Guido van Rossum in 1991. It emphasizes readability and lets developers express concepts in fewer lines of code compared to languages like C++ or Java."
        ]
    },
    "flask": {
        "keywords": ["flask", "what is flask", "flask framework", "microframework", "why flask", "tell me about flask"],
        "responses": [
            "Flask is a lightweight web framework for Python. It is classified as a 'microframework' because it does not require particular tools or libraries, giving developers complete flexibility to choose their database and project structure! 🌐",
            "Flask is a highly flexible, simple, and extensible Python microframework. It is exceptionally easy to set up, making it the perfect choice for creating quick prototypes, REST APIs, and simple web projects!"
        ]
    },
    "programming": {
        "keywords": ["programming", "what is programming", "coding", "what is coding", "how to code", "learn programming", "developer"],
        "responses": [
            "Programming is the process of writing instructions (code) that a computer can execute to solve problems, automate repetitive tasks, or create software! It's like writing a precise recipe for a computer to follow. 💻",
            "Coding is how we talk to computers to make things happen. By learning to code, you can build websites, develop mobile applications, automate tasks, design games, and shape the digital world!"
        ]
    },
    "internship": {
        "keywords": ["internship", "internships", "intern", "get an internship", "career", "job", "work experience", "experience"],
        "responses": [
            "Internships are entry-level positions designed to give students or career-changers real-world, hands-on experience in a professional environment. Building solid projects, like this Python/Flask chatbot, is a fantastic way to boost your portfolio and catch recruiters' attention! 💼",
            "To land a programming internship, focus on mastering one core language (like Python), build and document projects on GitHub, practice basic algorithm solving, and keep refining your resume. Hands-on learning is key!"
        ]
    },
    "thank_you": {
        "keywords": ["thank you", "thanks", "appreciate", "thankful", "grateful", "awesome", "perfect"],
        "responses": [
            "You are very welcome! I'm glad I could help. Let me know if you need anything else! 🌟",
            "My absolute pleasure! I'm always here to support your coding journey. Happy coding!",
            "Anytime! Feel free to ask more questions if they come up. 😊"
        ]
    },
    "how_are_you": {
        "keywords": ["how are you", "how are you doing", "how r u", "how do you do", "are you okay", "are you fine"],
        "responses": [
            "I'm doing great, thanks for asking! 😊 How can I help you today?",
            "I'm fine, thanks! I'm ready to help with your coding questions. 💡",
            "All good! I'm here and ready to assist you."
        ]
    },
    "goodbye": {
        "keywords": ["bye", "goodbye", "see you", "farewell", "quit", "exit", "talk to you later"],
        "responses": [
            "Goodbye! Keep practicing, keep building, and happy coding! 🌟",
            "Bye! Looking forward to chatting with you again soon. Take care!",
            "Farewell! Don't hesitate to reach out the next time you have programming questions."
        ]
    }
}

# Standard default responses when the user's message matches nothing in our dictionary
DEFAULT_RESPONSES = [
    "I'm sorry, I didn't quite catch that. 🧐 Could you please rephrase your question? You can ask me about Python, Flask, coding, or internships!",
    "Hmm, I am not sure about that one! Try asking me 'What is Python?', 'What is Flask?', or asking about internship tips! 🤖",
    "I'm still learning! That topic is outside my knowledge base for now. Feel free to ask questions about programming, Python, Flask, or internships! 💻"
]

def get_chatbot_reply(user_message, use_ai=None):
    global chat_history

    if use_ai is None:
        use_ai = USE_AI

    def match_creator_question(message):
        cleaned = message.lower().strip()
        cleaned = re.sub(r'[^\w\s]', '', cleaned)

        creator_keywords = [
            "who made you", "who created you", "who built you", "who is your creator",
            "aapko kisne banaya", "aap kisne banaya", "main ne tumhe banaya", "tumhe banaya", "main ne banaya",
            "i made you", "you were made by me", "you were created by me"
        ]
        return any(keyword in cleaned for keyword in creator_keywords)

    def match_local_profile(message):
        cleaned = message.lower().strip()
        cleaned = re.sub(r'[^\w\s]', '', cleaned)
        words = cleaned.split()

        matches = 0
        for keyword in CHATBOT_KNOWLEDGE["personal_profile"]["keywords"]:
            if " " in keyword:
                if keyword in cleaned:
                    matches += 2
            else:
                if keyword in words:
                    matches += 1
        return matches > 0

    if use_ai:
        if match_creator_question(user_message):
            reply = "I was created by you, Adil Khan. You are the maker of this chatbot, and this project belongs to you."
            chat_history.append({
                "role": "user",
                "content": user_message
            })
            chat_history.append({
                "role": "assistant",
                "content": reply
            })
            if len(chat_history) > 20:
                chat_history = chat_history[-20:]
            return reply

        if match_local_profile(user_message):
            reply = random.choice(CHATBOT_KNOWLEDGE["personal_profile"]["responses"])
            chat_history.append({
                "role": "user",
                "content": user_message
            })
            chat_history.append({
                "role": "assistant",
                "content": reply
            })
            if len(chat_history) > 20:
                chat_history = chat_history[-20:]
            return reply

        try:
            messages = [
                {
                    "role": "system",
                    "content": SYSTEM_INSTRUCTION
                }
            ]

            # Purani history add karo
            messages.extend(chat_history)

            # User message add karo
            messages.append({
                "role": "user",
                "content": user_message
            })

            response = client.chat.completions.create(
                model="openai/gpt-4o-mini",
                messages=messages,
                max_tokens=500
            )

            reply = response.choices[0].message.content

            # History save karo
            chat_history.append({
                "role": "user",
                "content": user_message
            })

            chat_history.append({
                "role": "assistant",
                "content": reply
            })

            # History limit
            if len(chat_history) > 20:
                chat_history = chat_history[-20:]

            return reply

        except Exception as e:
            print("OPENROUTER ERROR:", e)

    if match_creator_question(user_message):
        return "I was created by you, Adil Khan. You are the maker of this chatbot, and this project belongs to you."

    # Offline fallback
    cleaned_message = user_message.lower().strip()
    cleaned_message = re.sub(r'[^\w\s]', '', cleaned_message)

    words = cleaned_message.split()

    matched_category = None
    max_matches = 0

    for category, content in CHATBOT_KNOWLEDGE.items():
        matches = 0

        for keyword in content["keywords"]:
            if " " in keyword:
                if keyword in cleaned_message:
                    matches += 2
            else:
                if keyword in words:
                    matches += 1

        if matches > max_matches:
            max_matches = matches
            matched_category = category

    if matched_category:
        return random.choice(
            CHATBOT_KNOWLEDGE[matched_category]["responses"]
        )

    return random.choice(DEFAULT_RESPONSES)
@app.route('/')
def home():
    """Renders the main chatbot interface page."""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """
    Receives JSON payload with user message, processes it, 
    and returns the chatbot's response in JSON format.
    """
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({"status": "error", "message": "No message provided."}), 400
        
    user_message = data['message']
    mode = data.get('mode', 'online')
    bot_response = get_chatbot_reply(user_message, use_ai=(mode == 'online'))
    
    return jsonify({
        "status": "success",
        "response": bot_response
    })

if __name__ == '__main__':
    # Run the Flask app on localhost:5000
    app.run(debug=True, host='127.0.0.1', port=5000)
