STROKA=[]
result = ""

while True:
    slova = input("Введите слово или напишите stop для выхода их про: ")

    if slova == "stop":
        print("Цикл остановлен.")
        break

    STROKA.append(slova)
    result += STROKA[-1] + " "

print(result)





