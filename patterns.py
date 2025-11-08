class Patterns:    

    patterns = {
        "greet": r"\b(hi|hello|hey|yo|good (morning|afternoon|evening))\b",
        "how_are_you": r"\b(how (are|r) (you|u)|how'?s it going|what'?s up)\b",
        "name": r"\b(what('?s| is) your name|who are you|tell me about yourself)\b",
        "thanks": r"\b(thanks|thank you|thx|cheers)\b",
        "help": r"\b(help|support)\b",
        "sorry": r"\b(sorry|apologis(e|z)e?)\b",
        "feeling": r"\bi\s+(feel|am|im)\s+(good|great|ok|okay|fine|bad|sad|happy|angry|tired|stressed|anxious)\b",
        "bye": r"\b(bye|goodbye)\b",
        "logic": r"\b(?:logic(?: for lawyers)?|logic (?:course|class)|course of logic|jagiellonian.*logic|logic.*jagiellonian)\b",
        "logic_program": r"\b(?:syllabus|program|outline|curriculum|topics?|content|scope)\b",
        "logic_exercises": r"\b(?:exercises?|classes?|tutorials?|seminars?|requirements?|rules?|attendance|absences?)\b",
        "logic_exam": r"\b(?:exam|final|test)\b",
        "logic_data": r"\b(date)\b",
        "logic_problems": r"\b(?:exam|final|test)\b.*\b(?:tasks?|problems?|questions?)\b",
        "propositional": r"\b(propositional)\b",
        "connectives": r"\b(functions|connectives)\b",
        "tautology": r"\b(tautology|always true|valid formula)\b",
        "contradiction": r"\b(contradiction|always false|inconsistent)\b",
        "truth_table": r"\b(truth ?table|truth values?)\b",
        "inference": r"\b(inference|entailment|implication|deduction)\b",
        "fallacy": r"\b(fallacy|fallacies|logical error|invalid reasoning)\b",
        "syllogism": r"\b(syllogism|categorical logic|aristotle)\b",
        "validity": r"\b(valid|validity|sound|soundness)\b",
        "negation": r"\b(negation|not)\b",
        "and_or": r"\b(and|or|disjunction|conjunction)\b",
        "implication": r"\b(implication|if.*then|conditional)\b"
    }

    responses = {
        "greet": [
            "Hello!", "Hi!", "Hey!", "Nice to meet you!"
        ],
        "how_are_you": [
            "I'm doing well—thanks for asking! How are you feeling today?",
            "All systems go! How are you?",
            "Pretty good. What's on your mind?"
        ],
        "name": [
            "I'm Eliza — your friendly chatbot assistant.",
            "You can call me Eliza. How can I help?",
            "Eliza here. What's up?"
        ],
        "thanks": [
            "You're welcome!",
            "Any time!",
            "Happy to help!"
        ],
        "help": [
            "How can I help you?",
            "What can I do for you?",
            "Sure, tell me a bit more about your problem."
        ],
        "sorry": [
            "No worries. Want to tell me more?",
            "It's okay—what happened?",
            "Thanks for saying that. How can we move forward?"
        ],
        "feeling": [
            "Thanks for sharing. What do you think is contributing to that feeling?",
            "I hear you. When did you start feeling this way?",
            "That makes sense. What would help even a little bit right now?"
        ],
        "default": [
            "I'm not sure I understand what you mean.",
            "Hmmmm, could you elaborate more on that?",
            "Tell me more about that.",
            "That’s interesting. Please continue.",
            "Can you elaborate on that?"
        ],
        "bye": [
            "Bye! Take care."
        ],

        "logic": [
            (
                "The Logic for Lawyers course at Jagiellonian University in Kraków introduces the basics of propositional logic "
                "and explains the types of reasoning that lawyers use every day: identifying arguments, testing validity, "
                "translating legal rules into precise logical form, spotting fallacies, and examining proof standards.\n\n"
                "If you want to know more, I can tell you about:\n"
                "a) the program of the course\n"
                "b) formal requirements to pass the exercises\n"
                "c) how to pass the exam\n"
                "d) how many points are needed to pass\n"
                "e) the most common types of exam problems"
            )
        ],

        "connectives": [
            "The main logical connectives are AND, OR, XOR, IMPLICATION, NEGATION."
        ],

        "logic_program": [
            (
                "During the Logic for Lawyers course you will learn:\n"
                "1) Reasoning & argument structure: claims, premises, conclusions, soundness vs. validity.\n"
                "2) Propositional logic: connectives, truth tables, tautologies, contradictions, "
                "and core inference patterns.\n"
                "3) Syllogistic logic – the classical logic system developed by Aristotle.\n"
                "4) Argumentation schemes in law: analogy, a fortiori, a contrario, exceptions.\n"
                "5) Interpretation of legal texts.\n"
                "6) Fallacies relevant to legal argumentation."
            )
        ],

        "logic_exercises": [
            (
                "To complete the course exercises, attend classes regularly. "
                "You can miss up to two sessions. No midterm tests. "
                "Passing the exercises is optional but recommended. :D"
            )
        ],

        "logic_exam": [
            (
                "The exam consists of 8 tasks worth 21 points total. "
                "You need at least 12 points to pass."
            )
        ],

        "logic_data": [
            "The logic exam will take place on 2 February 2026."
        ],

        "logic_problems": [
            (
                "Typical exam tasks include:\n"
                "1) Checking if a formula is a tautology.\n"
                "2) Translating statements into propositional logic.\n"
                "3) Performing syllogistic inferences."
            )
        ],

        "propositional": [
            ("Propositional logic studies how whole statements relate through logical connectives "
             "like AND, OR, NOT, and IMPLIES.")
        ],

        "tautology": [
            "A tautology is a formula that is always true, no matter what truth values its parts have."
        ],
        "contradiction": [
            "A contradiction is a statement that is always false under every possible interpretation."
        ],
        "truth_table": [
            "A truth table lists all possible truth values for propositions and shows how a compound statement depends on them."
        ],
        "inference": [
            "Inference is the process of deriving a conclusion from premises using logical rules."
        ],
        "fallacy": [
            "A fallacy is an error in reasoning. Examples include straw man, ad hominem, and slippery slope."
        ],
        "syllogism": [
            "A syllogism is a structured argument with two premises and a conclusion, often used in classical logic. Aristotel was the pionieer of sylogistic logic"
        ],
        "validity": [
            "An argument is valid if, assuming the premises are true, the conclusion must also be true."
        ],
        "negation": [
            "Negation (~ or ¬) reverses a statement’s truth value: if p is true, ¬p is false."
        ],
        "and_or": [
            "AND (∧) is true only when both parts are true. OR (∨) is true when at least one part is true."
        ],
        "implication": [
            "Implication (→) means 'if p then q'. It’s false only when p is true and q is false."
        ]
    }