"""
AI Quiz Generator - Main Application
A terminal-based quiz system that tests knowledge across various topics
"""

import random
import time
import os
from questions import QUIZ_QUESTIONS, get_all_categories, get_difficulties, get_questions


class QuizGenerator:
    def __init__(self):
        self.score = 0
        self.total_questions = 0
        self.correct_answers = 0
        self.wrong_answers = 0
        self.category = None
        self.difficulty = None
        
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_header(self):
        """Display quiz header"""
        print("=" * 60)
        print(" " * 18 + "AI QUIZ GENERATOR")
        print("=" * 60)
        print()
    
    def display_welcome(self):
        """Display welcome message"""
        self.clear_screen()
        self.display_header()
        print("Welcome to the AI Quiz Generator!")
        print("Test your knowledge across various topics.")
        print("\n📚 Features:")
        print("  • Multiple categories to choose from")
        print("  • Different difficulty levels")
        print("  • Instant feedback on answers")
        print("  • Detailed score report")
        print("\n" + "-" * 60)
        input("\nPress Enter to start the quiz...")
    
    def select_category(self):
        """Let user select quiz category"""
        self.clear_screen()
        self.display_header()
        print("📂 SELECT QUIZ CATEGORY")
        print("-" * 60)
        
        categories = get_all_categories()
        for idx, category in enumerate(categories, 1):
            print(f"  {idx}. {category}")
        
        while True:
            try:
                print()
                choice = int(input(f"Enter your choice (1-{len(categories)}): "))
                if 1 <= choice <= len(categories):
                    self.category = categories[choice - 1]
                    return
                else:
                    print(f"❌ Please enter a number between 1 and {len(categories)}")
            except ValueError:
                print("❌ Invalid input! Please enter a number.")
    
    def select_difficulty(self):
        """Let user select difficulty level"""
        self.clear_screen()
        self.display_header()
        print(f"📊 SELECT DIFFICULTY LEVEL")
        print(f"Category: {self.category}")
        print("-" * 60)
        
        difficulties = get_difficulties()
        print("  1. Easy   (⭐)")
        print("  2. Medium (⭐⭐)")
        print("  3. Hard   (⭐⭐⭐)")
        
        while True:
            try:
                print()
                choice = int(input(f"Enter your choice (1-{len(difficulties)}): "))
                if 1 <= choice <= len(difficulties):
                    self.difficulty = difficulties[choice - 1]
                    return
                else:
                    print(f"❌ Please enter a number between 1 and {len(difficulties)}")
            except ValueError:
                print("❌ Invalid input! Please enter a number.")
    
    def ask_question(self, question_data, question_number):
        """Display and ask a single question"""
        print(f"\n{'=' * 60}")
        print(f"Question {question_number}/{self.total_questions}")
        print(f"{'=' * 60}")
        print(f"\n❓ {question_data['question']}\n")
        
        for idx, option in enumerate(question_data['options'], 1):
            print(f"  {idx}. {option}")
        
        while True:
            try:
                print()
                answer = int(input("Your answer (1-4): "))
                if 1 <= answer <= 4:
                    return answer
                else:
                    print("❌ Please enter a number between 1 and 4")
            except ValueError:
                print("❌ Invalid input! Please enter a number.")
    
    def check_answer(self, user_answer, correct_answer, question_data):
        """Check if answer is correct and provide feedback"""
        if user_answer == correct_answer:
            print("\n✅ Correct! Well done!")
            self.correct_answers += 1
            self.score += 10  # 10 points per correct answer
            time.sleep(1.5)
            return True
        else:
            print(f"\n❌ Wrong! The correct answer was: {correct_answer}. {question_data['options'][correct_answer-1]}")
            self.wrong_answers += 1
            time.sleep(2)
            return False
    
    def run_quiz(self):
        """Main quiz execution"""
        questions = get_questions(self.category, self.difficulty)
        
        if not questions:
            print("\n❌ No questions available for this category and difficulty.")
            return
        
        self.total_questions = len(questions)
        
        # Shuffle questions for randomness
        random.shuffle(questions)
        
        self.clear_screen()
        self.display_header()
        print(f"📝 Starting Quiz!")
        print(f"Category: {self.category}")
        print(f"Difficulty: {self.difficulty.capitalize()}")
        print(f"Total Questions: {self.total_questions}")
        print("\nGet ready...")
        time.sleep(2)
        
        # Ask all questions
        for idx, question in enumerate(questions, 1):
            self.clear_screen()
            self.display_header()
            
            user_answer = self.ask_question(question, idx)
            self.check_answer(user_answer, question['answer'], question)
        
        # Display results
        self.display_results()
    
    def display_results(self):
        """Display final quiz results"""
        self.clear_screen()
        self.display_header()
        
        percentage = (self.correct_answers / self.total_questions) * 100
        
        print("🎉 QUIZ COMPLETED!")
        print("=" * 60)
        print(f"\n📊 YOUR RESULTS:")
        print("-" * 60)
        print(f"  Category:         {self.category}")
        print(f"  Difficulty:       {self.difficulty.capitalize()}")
        print(f"  Total Questions:  {self.total_questions}")
        print(f"  Correct Answers:  {self.correct_answers} ✅")
        print(f"  Wrong Answers:    {self.wrong_answers} ❌")
        print(f"  Total Score:      {self.score}/{self.total_questions * 10}")
        print(f"  Percentage:       {percentage:.2f}%")
        print("-" * 60)
        
        # Performance feedback
        print(f"\n💬 Performance: ", end="")
        if percentage >= 90:
            print("🌟 Outstanding! You're a master!")
        elif percentage >= 75:
            print("👍 Great job! Well done!")
        elif percentage >= 60:
            print("👌 Good effort! Keep practicing!")
        elif percentage >= 40:
            print("📚 Not bad! Study more to improve!")
        else:
            print("💪 Keep learning! Practice makes perfect!")
        
        print("\n" + "=" * 60)
    
    def play_again(self):
        """Ask if user wants to play again"""
        print()
        while True:
            choice = input("Do you want to take another quiz? (yes/no): ").lower()
            if choice in ['yes', 'y']:
                return True
            elif choice in ['no', 'n']:
                return False
            else:
                print("❌ Please enter 'yes' or 'no'")
    
    def start(self):
        """Start the quiz application"""
        self.display_welcome()
        
        while True:
            # Reset scores for new quiz
            self.score = 0
            self.correct_answers = 0
            self.wrong_answers = 0
            
            # Select category and difficulty
            self.select_category()
            self.select_difficulty()
            
            # Run the quiz
            self.run_quiz()
            
            # Ask to play again
            if not self.play_again():
                break
        
        # Goodbye message
        self.clear_screen()
        self.display_header()
        print("Thank you for using AI Quiz Generator!")
        print("Keep learning and improving! 🚀")
        print("\n" + "=" * 60)


def main():
    """Main entry point"""
    quiz = QuizGenerator()
    quiz.start()


if __name__ == "__main__":
    main()
