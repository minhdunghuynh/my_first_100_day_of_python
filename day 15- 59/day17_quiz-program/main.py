from question_model import QuestionItem
from quiz_brain import QuizProgram
from data import question_data
from random import randint

question_bank = []

for each_dictionary in question_data:
    question_text = each_dictionary["text"]
    question_answer = each_dictionary["answer"]
    question_item = QuestionItem(q_text=question_text, q_answer=question_answer)

    question_bank.append(question_item)


quiz_program = QuizProgram(question_list=question_bank)
appeared_question_number = []

while quiz_program.question_level < 10:

    a_random_question_number = randint(0, len(question_bank) - 1)
    while a_random_question_number in appeared_question_number:
        a_random_question_number = randint(0, len(question_bank))
    appeared_question_number.append(a_random_question_number)

    quiz_program.next_question(question_bank[a_random_question_number].question, question_bank[a_random_question_number].answer)

print("\n" * 3)
print("You have completed the quiz!")
print(f"Your final score is {quiz_program.score}/{quiz_program.question_level}")



