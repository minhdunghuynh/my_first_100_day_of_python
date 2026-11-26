class QuizProgram:

    def __init__(self, question_list):
        self.question_level = 0
        self.question_list = question_list
        self.score = 0


    def next_question(self, random_question, its_answer):

        your_answer = input(f"Q{self.question_level + 1}: {random_question} (True/False):").strip()

        if your_answer.lower() == its_answer.lower():
            self.question_level += 1
            self.score += 1
            print("You're correct!")

        else:
            self.question_level += 1
            self.score += 0
            print("Oops! That's wrong.")

        print(f"Your score is: {self.score}/{self.question_level}.")
        print("\n" * 2)











