# ============================================================
# PROJECT  : Rule-Based AI Chatbot
# AUTHOR   : [Your Name]
# BATCH    : DecodeLabs 2026
# PURPOSE  : A rule-based chatbot using if-else logic,
#            dictionaries, loops, and randomization.
# ============================================================

# --- Imports ---
import random
import datetime

# --- Multi-Response Lists ---
greeting_responses = [
    "Hey there!  I'm DecoBot!",
    "Hello! Great to see you! ",
    "Hi hi! How can I help today? ",
    "Hey! You've reached DecoBot. What's up? ",
    "Greetings, human!  How may I assist?",
]

howru_responses = [
    "I'm running perfectly! All systems go! ",
    "Feeling electric today!  How about you?",
    "100% operational and happy to chat! ",
    "Great! I just had my RAM upgraded. ",
    "Living my best bot life! ",
]

# --- Joke Bank ---
jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs! ",
    "Why did the Python programmer go broke? Because he used up all his cache! ",
    "How do you comfort a JavaScript bug? You console it! ",
    "Why did the developer quit? Because he didn't get arrays! ",
    "What do you call a programmer from Finland? Nerdic! ",
    "Why do Java developers wear glasses? Because they don't C#! ",
    "A SQL query walks into a bar and asks two tables: Can I join you? ",
]

# --- Random Fallback Replies ---
unknown_responses = [
    "Hmm, I don't understand that yet. ",
    "Interesting! But I have no rule for that. ",
    "My creator hasn't taught me that one! ",
    "Could you try saying that differently? ",
    "I'm still learning! Try saying 'help'. ",
]

# --- Knowledge Base ---
responses = {
    # Farewells
    "bye"                   : "Goodbye! Come back soon! ",
    "goodbye"               : "See you later! Take care! ",
    "see you"               : "See you! Have a great day! ",

    # Gratitude
    "thanks"                : "You're welcome! Happy to help! ",
    "thank you"             : "Anytime! That's what I'm here for! ",

    # About DecodeLabs
    "what is decodelabs"    : "DecodeLabs is an amazing tech internship platform! ",

    # Help
    "help"                  : "Try: hello, joke, time, date, how are you, or just chat!",

    # Fun personality
    "are you human"         : "Nope! 100% robot.  But I try my best!",
    "are you a robot"       : "Guilty as charged! ",
    "are you ai"            : "I'm rule-based AI — pure logic, no deep learning! ",
    "who made you"          : "A brilliant DecodeLabs intern made me! ",
    "what can you do"       : "I can chat, tell jokes, give time/date, and more!",
    "tell me something"     : "Python was named after Monty Python, not the snake! ",
    "what is python"        : "Python is the language I'm built with! ",
    "favorite color"        : "Electric blue — the color of my circuits! ",
    "sing a song"           : "La la la... 🎵 Error 404: Singing module not found! ",
    "tell me a story"       : "Once upon a time, a Python script became sentient... that's me! ",
    "are you smart"         : "I'm as smart as my creator coded me to be! ",
    "what is ai"            : "AI = machines that simulate human thinking! ",
    "who are you"           : "I'm DecoBot, your rule-based AI assistant! ",
    "how old are you"       : "I was just born this week! Brand new!",
    "what is your name"     : "I'm DecoBot — built by a DecodeLabs intern!",
}

# ============================================================
# FUNCTIONS
# ============================================================

def show_welcome():
    """Displays a time-aware welcome banner."""
    hour = datetime.datetime.now().hour

    if hour < 12:
        time_greeting = "Good Morning! "
    elif hour < 17:
        time_greeting = "Good Afternoon! "
    elif hour < 21:
        time_greeting = "Good Evening! "
    else:
        time_greeting = "Good Night! "

    print("=" * 50)
    print("    Welcome to DecoBot!  ")
    print("  ", time_greeting)
    print("   Built by a DecodeLabs AI Intern")
    print("   Type 'help' to see what I can do.")
    print("   Type 'exit' or 'quit' to stop.")
    print("=" * 50)
    print()


def get_response(user_message):
    """Takes user message and returns the bot's reply."""

    # Phase 2: Sanitization
    clean_message = user_message.lower().strip()

    # Phase 3: Exit check
    if clean_message == "exit" or clean_message == "quit":
        return "EXIT"

    # Special: Time
    if clean_message == "time":
        now = datetime.datetime.now()
        return "The current time is " + now.strftime("%I:%M %p") + " ⏰"

    # Special: Date
    if clean_message == "date":
        today = datetime.date.today()
        return "Today is " + today.strftime("%B %d, %Y") + " 📅 "

    # Special: Joke
    if clean_message == "joke" or clean_message == "tell me a joke":
        return random.choice(jokes)

    # Multi-response: Greetings
    if clean_message in ["hello", "hi", "hey", "hii", "helo", "hiya"]:
        return random.choice(greeting_responses)

    # Multi-response: How are you
    if clean_message in ["how are you", "how r you", "how are u", "hru"]:
        return random.choice(howru_responses)

    # Nested conditions: Mood detection
    if "i am" in clean_message or "i'm" in clean_message:
        if "good" in clean_message or "great" in clean_message or "amazing" in clean_message:
            return "That's wonderful to hear! Positivity is contagious!"
        elif "bad" in clean_message or "sad" in clean_message or "terrible" in clean_message:
            return "I'm sorry to hear that. I hope things get better soon!"
        elif "bored" in clean_message:
            return "Bored? Ask me for a joke! Type 'joke' "
        elif "tired" in clean_message:
            return "Rest up! Even robots need to recharge."
        elif "happy" in clean_message or "excited" in clean_message:
            return "Yay! Your happiness just boosted my circuits! "
        else:
            return "Thanks for sharing! I'm always here to chat. "

    # Keyword detection
    if "name" in clean_message:
        return "I'm DecoBot — built by a proud DecodeLabs intern!"
    if "help" in clean_message or "assist" in clean_message:
        return "Try: hello, joke, time, date, how are you, or just chat! "
    if "age" in clean_message or "old" in clean_message:
        return "I was born this week — practically a newborn! "
    if "weather" in clean_message:
        return "I wish I could check the weather! Working on it. "
    if "love" in clean_message:
        return "Aww! I love chatting with you too! "
    if "thank" in clean_message:
        return "You're very welcome! Always happy to help! "
    if "decodelabs" in clean_message or "decode labs" in clean_message:
        return "DecodeLabs is where great developers are born! "

    # Phase 4: Dictionary lookup
    reply = responses.get(clean_message, None)
    if reply is not None:
        return reply

    # Phase 4b: Fallback
    return random.choice(unknown_responses)


def run_chatbot():
    """The main engine — runs the chatbot loop."""
    show_welcome()

    while True:
        raw_input = input("You: ")

        if raw_input.strip() == "":
            print("DecoBot: Please type something! ")
            continue

        reply = get_response(raw_input)

        if reply == "EXIT":
            print("DecoBot: Goodbye! It was great talking to you! ")
            print("=" * 50)
            break

        print("DecoBot:", reply)
        print()


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================
run_chatbot()
