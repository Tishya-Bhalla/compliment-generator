import random

compliments = [
    "You’re doing amazing, Tishya!",
    "Your mindset is elite.",
    "You learn insanely fast.",
    "Your discipline is going to make you unstoppable.",
    "You’re becoming a builder already."
]

name = input("Enter your name: ")
choice = random.choice(compliments)
print(f"{name}, {choice}")
