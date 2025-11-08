from random import randint
import re
import time
import string
from patterns import Patterns


sleeping_time = 0.01

class Eliza:

    default = 'default'

    patterns = Patterns.patterns
    responses = Patterns.responses

    @staticmethod
    def process_input():
        text = input()
        text = text.lower()
        text = text.translate(str.maketrans("", "", string.punctuation))
        return text

    @staticmethod
    def pattern_matching(text):
        matched_keys = []
        for key, pattern in Eliza.patterns.items():
            if re.findall(pattern, text):
                matched_keys.append(key)
        return matched_keys if matched_keys else [Eliza.default]

    @staticmethod
    def response(keys):
        chosen = []
        for key in keys:
            options = Eliza.responses.get(key, Eliza.responses[Eliza.default])
            idx = randint(0, 100) % len(options)
            chosen.append(options[idx])
        answer = " ".join(chosen)

        for ch in answer:
            time.sleep(sleeping_time)
            print(ch, flush=True, end="")
        print("\n")

    @staticmethod
    def chat():
        print("\033[95m")  # magenta text
        print("=" * 60)
        print("WELCOME TO ELIZA CHATBOT".center(60))
        print("=" * 60)
        print("\033[94m")  # blue text
        print("This version of Eliza is your friendly assistant for the".center(60))
        print("LOGIC FOR LAWYERS course at Jagiellonian University, Kraków.".center(60))
        print("\033[0m")
        print("-" * 60)
        print("It can tell you about:".center(60))
        print("• the course program and topics".center(60))
        print("• how to pass exercises and the exam".center(60))
        print("• exam date and common exam problems".center(60))
        print("-" * 60)
        print("\033[92m")  # green text
        print("But if you wish, you can also talk about your feelings and thoughts to some extent.".center(60))
        print("=" * 60)
        print("\033[0m")  # reset colors
        idx = randint(0, 100) % len(Eliza.responses['greet'])
        hello = Eliza.responses['greet'][idx]
        say_hello = f'{hello} I am Eliza. Your friendly chatbot assistant. How can I help you?'
        for ch in say_hello:
            time.sleep(sleeping_time)
            print(ch, flush=True, end="")
        print("\n")
        while True:
            text = Eliza.process_input()
            keys = Eliza.pattern_matching(text)

            if 'bye' in keys:
                Eliza.response(['bye'])
                break
    
            Eliza.response(keys)
