# 🎯 AI Quiz Generator

A Python-based terminal quiz application that automatically asks questions, checks answers, calculates scores, and displays results. Perfect for testing knowledge across various topics with different difficulty levels.

## 📋 Project Overview

The AI Quiz Generator is an interactive command-line application designed to help students learn Python fundamentals while creating an engaging quiz experience. The project demonstrates:

- User input handling and validation
- Data structures (lists, dictionaries)
- Functions and modular programming
- Control flow (loops and conditionals)
- Object-Oriented Programming (OOP)
- Terminal interface design

## ✨ Features

- **Multiple Categories**: Choose from Python Basics, Data Structures, and General Knowledge
- **Difficulty Levels**: Easy, Medium, and Hard questions
- **Interactive Interface**: User-friendly terminal-based UI
- **Instant Feedback**: Get immediate results after each answer
- **Score Tracking**: Track correct/wrong answers and calculate percentages
- **Performance Analysis**: Receive personalized feedback based on performance
- **Randomized Questions**: Questions appear in random order for variety
- **Play Again**: Take multiple quizzes in one session

## 🗂️ Project Structure

```
AI_Quiz_Generator/
│
├── quiz_generator.py    # Main application file
├── questions.py         # Questions database
├── README.md           # Project documentation
└── requirements.txt    # Python dependencies (if any)
```

## 🛠️ Technologies Used

- **Python 3.x**: Core programming language
- **Standard Library**: 
  - `random`: For shuffling questions
  - `time`: For delays and timing
  - `os`: For terminal operations

## 🚀 How to Run the Project

### Prerequisites

- Python 3.6 or higher installed on your system
- Terminal or Command Prompt access

### Step 1: Download/Extract the Project

Extract the ZIP file to your desired location.

### Step 2: Navigate to Project Directory

```bash
cd AI_Quiz_Generator
```

### Step 3: Run the Application

```bash
python quiz_generator.py
```

### Alternative (if above doesn't work):

```bash
python3 quiz_generator.py
```

## 🎮 How to Use

1. **Launch the Application**: Run the quiz_generator.py file
2. **Press Enter**: Start the quiz
3. **Select Category**: Choose from available quiz categories
4. **Select Difficulty**: Pick Easy, Medium, or Hard level
5. **Answer Questions**: Enter numbers (1-4) for your answers
6. **View Results**: See your score and performance feedback
7. **Play Again**: Choose to take another quiz or exit

## 📊 Scoring System

- Each correct answer: **10 points**
- Wrong answer: **0 points**
- Performance levels:
  - 90%+: Outstanding 🌟
  - 75-89%: Great job 👍
  - 60-74%: Good effort 👌
  - 40-59%: Keep practicing 📚
  - Below 40%: Keep learning 💪

## 💡 Key Learning Concepts

This project helps understand:

1. **Python Basics**: Variables, data types, input/output
2. **Data Structures**: Lists, dictionaries, nested structures
3. **Functions**: Modular code organization
4. **OOP**: Classes, methods, attributes
5. **Control Flow**: If-else, loops, error handling
6. **User Interaction**: Input validation, user experience
7. **Terminal Operations**: Screen clearing, formatting

## 🔧 Customization Options

### Adding More Questions

Edit `questions.py` and add questions to existing categories:

```python
"your_category": {
    "easy": [
        {
            "question": "Your question?",
            "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
            "answer": 1  # Correct option number (1-4)
        }
    ]
}
```

### Creating New Categories

Add a new category in the `QUIZ_QUESTIONS` dictionary in `questions.py`.

### Changing Scoring

Modify the score increment in `quiz_generator.py`:

```python
self.score += 10  # Change 10 to your desired points
```

## 📸 Sample Output

```
============================================================
                  AI QUIZ GENERATOR
============================================================

Welcome to the AI Quiz Generator!
Test your knowledge across various topics.

📚 Features:
  • Multiple categories to choose from
  • Different difficulty levels
  • Instant feedback on answers
  • Detailed score report

------------------------------------------------------------
Press Enter to start the quiz...

============================================================
                  AI QUIZ GENERATOR
============================================================
📂 SELECT QUIZ CATEGORY
------------------------------------------------------------
  1. Python Basics
  2. Data Structures
  3. General Knowledge

Enter your choice (1-3): 1

[Quiz proceeds with questions and results...]

🎉 QUIZ COMPLETED!
============================================================

📊 YOUR RESULTS:
------------------------------------------------------------
  Category:         Python Basics
  Difficulty:       Easy
  Total Questions:  5
  Correct Answers:  4 ✅
  Wrong Answers:    1 ❌
  Total Score:      40/50
  Percentage:       80.00%
------------------------------------------------------------

💬 Performance: 👍 Great job! Well done!
```

## 🐛 Troubleshooting

**Issue**: "python: command not found"
- **Solution**: Try `python3 quiz_generator.py` instead

**Issue**: Module not found error
- **Solution**: Ensure both `quiz_generator.py` and `questions.py` are in the same directory

**Issue**: Screen not clearing properly
- **Solution**: This is normal on some terminals; the quiz will still work

## 📝 Future Enhancements

Possible improvements for the project:

- [ ] Add timer for each question
- [ ] Save quiz history to a file
- [ ] Create user profiles with progress tracking
- [ ] Add graphical user interface (GUI)
- [ ] Include multimedia questions (images)
- [ ] Export results as PDF report
- [ ] Add online leaderboard
- [ ] Implement question difficulty based on performance

## 👨‍💻 Author Information

**Project**: AI Quiz Generator  
**Purpose**: Educational mini-project for Python learning  
**Level**: Beginner to Intermediate  
**Submission Date**: May 2026

## 📄 License

This project is created for educational purposes. Feel free to modify and use for learning.

## 🙏 Acknowledgments

- Python Software Foundation for the programming language
- Educational institutions promoting hands-on learning
- Open-source community for inspiration

---

**Happy Learning! 🚀**

For questions or improvements, feel free to reach out or create an issue.
