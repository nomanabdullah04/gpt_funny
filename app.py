import random
import re
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Keyword-based funny replies (checked in order)
KEYWORD_REPLIES = {
    "bug": [
        "Have you tried staring at the code for 3 hours, closing your laptop, and praying?",
        "It's not a bug, it's an undocumented surprise feature. Put it on your resume.",
        "Classic fix: delete one line, get 47 new errors, undo, and suddenly everything works.",
        "That bug is just testing your emotional stability. You are failing, respectfully.",
        "Try adding a print('here') statement. Now add print('here2'). Welcome to senior engineering.",
    ],
    "exam": [
        "Don't worry, the exam only covers the 14 chapters you skipped and one slide from Week 2.",
        "Pro tip: writing 'By observation, it is trivial' gets you either 100% or expelled.",
        "You still have time to study! Just invent a time machine first. Use C for speed.",
        "Remember: the syllabus is a suggestion, the trauma is mandatory.",
        "If the question asks for time complexity, guess O(n log n) and look confident.",
    ],
    "assignment": [
        "Submission deadline: 11:59 PM. Brain startup time: 11:42 PM. Let's cook.",
        "Nothing builds character like naming your file final_FINAL_v3_actually_final.zip.",
        "Step 1: Read the rubric. Step 2: Panic. Step 3: Copy your own old code and still get errors.",
        "If it works on your laptop, tell the TA it's a 'cloud environment mismatch'.",
        "Start early? Sorry, my compiler doesn't recognize that keyword.",
    ],
    "sleep": [
        "Sleep is O(1) optional overhead. Caffeine is your primary dependency now.",
        "You can sleep right after fixing this one tiny CSS issue. (Narrator: it took 6 hours.)",
        "404 Error: Sleep schedule not found. Try rebooting after graduation.",
        "Scientists recommend 8 hours of sleep. CSE students recommend 8 cups of coffee and vibes.",
        "Just take a quick 20-minute nap. Set 9 alarms. Ignore all 9.",
    ],
    "python": [
        "Python is so readable! Until one sneaky space vs tab destroys your entire evening.",
        "In Python, you don't solve problems — you `import` someone else's solution and take the credit.",
        "Want to run it faster? Buy a faster laptop. That's the official Python optimization guide.",
        "My favorite Python feature is writing 3 lines of code and watching my fan sound like a jet engine.",
        "Python devs laugh at semicolons until they spend 40 minutes hunting one missing colon.",
    ],
}

# Random replies when no keyword matches
DEFAULT_REPLIES = [
    "Have you tried turning your laptop off and crying on? Works 60% of the time.",
    "Great question! I'm 94% confident the answer is either Stack Overflow or instant noodles.",
    "According to my advanced algorithm (an if-else chain), you should push to main and run.",
    "Interesting problem. Let me consult my neural network... wait, it's just a Python dictionary.",
    "That sounds like a 'tomorrow me' problem. Tomorrow me is super smart. Hopefully.",
    "Error 418: I'm a teapot, not a real AI. Try asking about a bug, exam, assignment, sleep, or python!",
    "Official CSE-GPT advice: comment out the failing part and pretend it never existed.",
]

# Regex patterns so matching feels smart (e.g. "exam" won't match "example", "bug" matches "debug")
KEYWORD_PATTERNS = {
    "bug": re.compile(r"(?:de)?bug", re.IGNORECASE),
    "exam": re.compile(r"\bexam", re.IGNORECASE),
    "assignment": re.compile(r"\bassignment", re.IGNORECASE),
    "sleep": re.compile(r"\bsleep", re.IGNORECASE),
    "python": re.compile(r"\bpython", re.IGNORECASE),
}


def get_funny_reply(message: str) -> tuple[str, str]:
    """Return a (reply, matched_keyword) pair based on the user's message."""
    for keyword, pattern in KEYWORD_PATTERNS.items():
        if pattern.search(message):
            return random.choice(KEYWORD_REPLIES[keyword]), keyword
    return random.choice(DEFAULT_REPLIES), "random"


@app.route("/")
def home():
    """Render the main CSE-GPT chat page."""
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """Receive a chat message as JSON and return a funny pre-written reply."""
    data = request.get_json(silent=True) or {}
    user_message = str(data.get("message", "")).strip()

    if not user_message:
        return jsonify({"error": "Type something first — even a cry for help counts!"}), 400

    reply, category = get_funny_reply(user_message)
    return jsonify({"reply": reply, "category": category})


if __name__ == "__main__":
    app.run(debug=True)
