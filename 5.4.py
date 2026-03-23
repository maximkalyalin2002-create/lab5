import random
correct=0
errors=0

while errors<3:

    a=random.randint(1,100)
    b=random.randint(1,100)
    primer=int(input(f"{a} + {b} = "))

    if primer==a+b:
        correct+=1
        print("Ответ правильный")
    else:
        errors += 1
        print("Ответ не правильный")

print("Игра окончена, количество верных ответов: ", correct)


