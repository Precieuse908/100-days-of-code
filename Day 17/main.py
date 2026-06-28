from question_model import Question
from data import question_data1
from quiz_brain import QuizBrain

question_bank = []

for qst in question_data1:
    question_txt = Question(qst["text"], qst["answer"])
    question_bank.append(question_txt)

questions = QuizBrain(question_bank)

while questions.still_has_questions():
    user_ans, question_ans = questions.next_question()
    questions.check_answer(user_ans, question_ans)
    print("\n\n\n")
