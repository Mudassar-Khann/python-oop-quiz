import random
from question import quiz_q


class Quiz:
    """A quiz class that compares answer of random question with user answer """

    def __init__(self):
        self.q_no = 1
        self.q_attempted = 0
        self.correct_a = 0


    def rnd_questions(self):
        question = random.choice(list(quiz_q))
        answer = str(quiz_q[question])
        user_answer = input(f"Q.{self.q_no}: {question}. (True/False)?: ").strip().capitalize()
        self.q_attempted += 1
        if user_answer == answer:
            self.correct_a += 1
            print("You got it right")
            print(f"The correct answer was: {answer}")
            print(f"your current score is: {self.correct_a}/{self.q_attempted}")
            return True

        else:
            print("You got it wrong")
            print(f"The correct answer was: {answer}")
            print(f"your current score is: {self.correct_a}/{self.q_attempted}")
            return False


quiz = Quiz()
quiz_streak = True
while quiz_streak:
    quiz.rnd_questions()
    if not quiz.rnd_questions():
        quiz_streak = False

