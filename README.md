# 🤖 DecoBot — Rule-Based AI Chatbot

> **DecodeLabs Industrial Training | Batch 2026 | AI Track | Project 1**

---

## What is this project?

DecoBot is a chatbot built using Python.
It talks to the user through the terminal (command prompt).
It uses simple rules — written by me — to understand and reply to messages.
No internet. No AI model. Pure Python logic.

---

##  What can DecoBot do?

-  Say hello and greet you
-  Tell programmer jokes (randomly!)
-  Tell you the current time
-  Tell you today's date
-  Detect your mood (happy, sad, bored, tired...)
-  Greet you differently in morning, afternoon, evening, and night
-  Understand many ways of asking the same thing
-  Handle ALL CAPS, lowercase, and extra spaces
-  Exit cleanly when you type 'exit' or 'quit'

---

##  Screenshot

![DecoBot Demo](screenshots/demo.png)

---

## How to Run This Project

### Step 1 — Make sure Python is installed
Download Python from: https://python.org
(Must be Python 3 or above)

### Step 2 — Download this project
Click the green "Code" button on this page → Click "Download ZIP"
Extract the ZIP file on your computer.


### Step 3 — Open the folder in terminal
```
cd decodelabs-chatbot
```

### Step 4 — Run the chatbot
```
python chatbot.py
```

### Step 5 — Start chatting!
The chatbot will start. Type any message and press Enter.
Type **exit** or **quit** to stop.

---

##  Example Conversation

```
==================================================
       Welcome to DecoBot!  
   Good Morning! 
   Built by a DecodeLabs AI Intern
   Type 'help' to see what I can do.
   Type 'exit' or 'quit' to stop.
==================================================

You: hello
DecoBot: Greetings, human! How may I assist?

You: joke
DecoBot: Why do programmers prefer dark mode? Because light attracts bugs! 

You: i am feeling sad
DecoBot: I'm sorry to hear that.  I hope things get better soon!

You: time
DecoBot: The current time is 10:35 AM 

You: date
DecoBot: Today is May 25, 2026 

You: what is python
DecoBot: Python is the language I'm built with! 

You: exit
DecoBot: Goodbye! It was great talking to you! 
==================================================
```

---

## Files in This Project

```
decodelabs-chatbot/
│
├── chatbot.py          → The main Python chatbot code
├── README.md           → This file (project description)
├── requirements.txt    → List of requirements (none needed!)
│
└── screenshots/
    └── demo.png        → Screenshot of the chatbot running
```

---

##  How Does It Work? (Simple Explanation)

The chatbot follows 5 steps every time you send a message:

```
STEP 1 — INPUT
You type a message.

STEP 2 — SANITIZATION
The message is cleaned.
"  HELLO  " becomes "hello"
(removes extra spaces, converts to lowercase)

STEP 3 — EXIT CHECK
Did you type "exit" or "quit"?
YES → Bot says goodbye and stops.
NO  → Continue to next step.

STEP 4 — FIND A RESPONSE
The bot checks your message against its rules:
- Is it a greeting? → Random greeting reply
- Is it a joke request? → Random joke
- Does it contain "i am sad/happy/bored"? → Mood response
- Does it match the dictionary? → Dictionary reply
- Nothing matched? → Random fallback reply

STEP 5 — OUTPUT
The bot prints its reply.
Then the loop starts again from Step 1.
```

---

##  Python Concepts Used in This Project

| Concept | Where I used it |
|---------|----------------|
| `print()` | Displaying bot responses |
| `input()` | Reading user messages |
| `while True` loop | Keeping the chatbot running |
| `if / elif / else` | Decision making |
| `break` | Stopping the loop on exit |
| `continue` | Skipping empty messages |
| Dictionaries | Storing all bot responses |
| `.get()` method | Looking up responses safely |
| `.lower()` | Converting input to lowercase |
| `.strip()` | Removing extra spaces |
| `random.choice()` | Picking random responses |
| `datetime` module | Getting current time and date |
| Functions (`def`) | Organizing code into clean blocks |
| Docstrings | Documenting each function |
| `in` operator | Checking if a word is in a message |
| Nested `if` | Mood detection logic |
| Comments (`#`) | Explaining the code |

---

##  Requirements

- Python 3.x (download from python.org)
- NO extra libraries needed!
- Uses only built-in Python modules: `random` and `datetime`

---

##  About the Developer

**Name:** Gnapika Devarakonda 

**Internship:** AI Engineering Track — DecodeLabs 2026

**Email:** devarakondagnapika@gmail.com

**GitHub:** https://github.com/Gnapika07/DecodeLabs-Internship-

---

## About DecodeLabs

DecodeLabs is a professional tech internship platform.
This project is **Project 1** of the AI track — the Foundation Phase.
It focuses on control flow, logic, and rule-based AI systems.

 Website: www.decodelabs.tech
 Phone: +91 89330 06408
 Location: Greater Lucknow, India

---

## What I Learned Building This

- How a chatbot processes user input step by step
- Why sanitization (cleaning input) is critical in AI systems
- How dictionaries are faster than if-elif chains (O(1) vs O(n))
- How to use randomization to make a bot feel more human
- How to structure a Python project professionally
- How to use Git and GitHub for version control

---

