"""
Questions Database for AI Quiz Generator
Contains quiz questions organized by category and difficulty
"""

QUIZ_QUESTIONS = {
    "Python Basics": {
        "easy": [
            {
                "question": "What is Python?",
                "options": ["A snake", "A programming language", "A game", "A database"],
                "answer": 2
            },
            {
                "question": "Which keyword is used to define a function in Python?",
                "options": ["function", "def", "func", "define"],
                "answer": 2
            },
            {
                "question": "What is the correct file extension for Python files?",
                "options": [".python", ".py", ".pt", ".pyt"],
                "answer": 2
            },
            {
                "question": "Which symbol is used for comments in Python?",
                "options": ["//", "/* */", "#", "<!--"],
                "answer": 3
            },
            {
                "question": "What does 'print()' do in Python?",
                "options": ["Calculates", "Displays output", "Creates variables", "Deletes data"],
                "answer": 2
            }
        ],
        "medium": [
            {
                "question": "Which data type is mutable in Python?",
                "options": ["Tuple", "String", "List", "Integer"],
                "answer": 3
            },
            {
                "question": "What does len() function return?",
                "options": ["Length of object", "Type of object", "Value of object", "Name of object"],
                "answer": 1
            },
            {
                "question": "How do you create a dictionary in Python?",
                "options": ["[]", "{}", "()", "<>"],
                "answer": 2
            },
            {
                "question": "What is the output of: 5 // 2?",
                "options": ["2.5", "2", "3", "Error"],
                "answer": 2
            },
            {
                "question": "Which loop is used when the number of iterations is unknown?",
                "options": ["for loop", "while loop", "do-while loop", "foreach loop"],
                "answer": 2
            }
        ],
        "hard": [
            {
                "question": "What is a decorator in Python?",
                "options": ["A design pattern", "A function modifier", "A class attribute", "A variable type"],
                "answer": 2
            },
            {
                "question": "What does *args allow in a function?",
                "options": ["Multiple return values", "Variable number of arguments", "Keyword arguments", "Default parameters"],
                "answer": 2
            },
            {
                "question": "What is the purpose of __init__ method?",
                "options": ["Initialize class", "Constructor", "Create objects", "All of the above"],
                "answer": 4
            }
        ]
    },
    
    "Data Structures": {
        "easy": [
            {
                "question": "Which is NOT a Python data structure?",
                "options": ["List", "Tuple", "Array", "Dictionary"],
                "answer": 3
            },
            {
                "question": "How do you access the first element of a list?",
                "options": ["list[0]", "list[1]", "list.first()", "list[-1]"],
                "answer": 1
            },
            {
                "question": "Which data structure uses key-value pairs?",
                "options": ["List", "Tuple", "Dictionary", "Set"],
                "answer": 3
            },
            {
                "question": "Can lists contain different data types?",
                "options": ["Yes", "No", "Only numbers", "Only strings"],
                "answer": 1
            }
        ],
        "medium": [
            {
                "question": "Which method adds an element to the end of a list?",
                "options": ["add()", "append()", "insert()", "push()"],
                "answer": 2
            },
            {
                "question": "What is the time complexity of list.append()?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n²)"],
                "answer": 1
            },
            {
                "question": "How do you remove duplicates from a list?",
                "options": ["Use set()", "Use unique()", "Use distinct()", "Use filter()"],
                "answer": 1
            }
        ]
    },
    
    "General Knowledge": {
        "easy": [
            {
                "question": "What does AI stand for?",
                "options": ["Artificial Intelligence", "Automated Interface", "Advanced Input", "Algorithmic Integration"],
                "answer": 1
            },
            {
                "question": "Which company developed ChatGPT?",
                "options": ["Google", "Microsoft", "OpenAI", "Meta"],
                "answer": 3
            },
            {
                "question": "What is machine learning?",
                "options": ["Human learning", "Computer learning from data", "Robot building", "Internet connection"],
                "answer": 2
            },
            {
                "question": "What is the full form of CPU?",
                "options": ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Control Processing Unit"],
                "answer": 1
            }
        ],
        "medium": [
            {
                "question": "What is the difference between AI and ML?",
                "options": ["No difference", "ML is a subset of AI", "AI is a subset of ML", "They are opposite"],
                "answer": 2
            },
            {
                "question": "What is supervised learning?",
                "options": ["Learning with labeled data", "Learning without data", "Random learning", "Manual coding"],
                "answer": 1
            }
        ]
    }
}


def get_all_categories():
    """Return list of all available quiz categories"""
    return list(QUIZ_QUESTIONS.keys())


def get_difficulties():
    """Return list of available difficulty levels"""
    return ["easy", "medium", "hard"]


def get_questions(category, difficulty):
    """Get questions for specific category and difficulty"""
    if category in QUIZ_QUESTIONS and difficulty in QUIZ_QUESTIONS[category]:
        return QUIZ_QUESTIONS[category][difficulty]
    return []
