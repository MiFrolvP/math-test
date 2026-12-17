import random

def generate_math_question(a, b):
    m1 = random.randint(a,b)
    m2 = random.randint(a,b)
    operator = random.choice("*+-/")
    return f"{m1} {operator} {m2}"


def check_answer(primer , result):
    try:
        c_answer = eval(primer)
        result = int(result)
        if c_answer == result:
            return True
        else:
            return False
    except:
        return False

  
def math_quiz(number_of_questions=5):
  
    accept = False
  
    for i in range(number_of_questions):
        primer = generate_math_question(1,10)
        print(primer)
        result = input()
        if check_answer(primer,result) == True:
            itog += 1

    print("Тест завершен.")
    print(f"Вы правильно решили {itog} из {number_of_questions} вопросов.")
    x = int(itog/number_of_questions *100)
    if x >= 80:
        print("Ваша оценка : 5")
        accept = True
    elif x >= 60 and x < 80:
        print("Ваша оценка : 4")
        accept = True
    elif x < 60 and x >= 40:
        print("Ваша оценка : 3")
        accept = True
    elif x < 40 and x >= 20:
        print("Ваша оценка : 2")
        accept = True
    elif x < 20:
        print("Это ужасно. Не позорься. Нормально реши.")
        accept = False

    return accept

while True:
  result_accept = math_quiz(7)
  if accept == True:
    print("Ты сдал")
    break
  else:
    print("Попробуй ещё раз")
