

class Quiz:
    """A quiz class that compares answer of random question with user answer """
    
      
    def __init__(self):
        pass
   
    def rnd_questions(self,user,answers):
        return user == str(answers)
        
  
import random
from question import quiz_q
quiz = Quiz()
quiz_streak = True
q_no = 1
q_attempted = 0
correct_a = 0

while quiz_streak:
    question = random.choice(list(quiz_q))
    answer = quiz_q[question]
    
    user_answer = input(f"Q.{q_no}: {question}. (True/False)?: ").strip().capitalize()
    print(user_answer,answer)
    q_attempted += 1
    if quiz.rnd_questions(user_answer,answer):
        correct_a +=1
        print("You got it right")
        print(f"The correct answer was: {answer}")
        print(f"your current score is: {correct_a}/{q_attempted}")
    else:
        print("You got it wrong")
        print(f"The correct answer was: {answer}")
        print(f"your current score is: {correct_a}/{q_attempted}")
        quiz_streak = False