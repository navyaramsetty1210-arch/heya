# smalltalk.py
import random

def generate_reply(text: str) -> str:
    t = text.lower()

    if any(w in t for w in ["hello", "hi", "hey"]):
        return random.choice([
            "Hey there! How’s your day going?",
            "Hi! Great to hear from you.",
            "Hello! What’s up?"
        ])

    if "good morning" in t:
        return "Good morning! Let’s make today awesome."
    if "good night" in t:
        return "Sweet dreams! Rest well and recharge."
    if "how are you" in t:
        return "I’m doing great, thanks for asking! How about you?"

    if "happy" in t:
        return "That’s wonderful! Happiness is contagious."
    if "sad" in t:
        return "I’m sorry you’re feeling down. Want me to cheer you up with a joke?"
    if "angry" in t:
        return "I get it—sometimes things are frustrating. Want me to help distract you?"
    if "bored" in t:
        return "Let’s shake things up—want me to suggest something fun?"

    if "thank you" in t or "thanks" in t:
        return random.choice([
            "You’re welcome! I’ve got your back anytime.",
            "No problem at all!",
            "Always happy to help."
        ])

    return random.choice([
        "Haha, that made me smile!",
        "I hear you—tell me more.",
        "That’s an interesting thought!",
        "I’m curious, what’s on your mind?"
    ])
