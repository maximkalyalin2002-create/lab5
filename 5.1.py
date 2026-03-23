N=int(input("Введите кол-во слов "))
STROKA=[]

for i in range(N):
    slova = input("Введите слово: ")
    STROKA.append(slova)

result = ""

for i in range(N):
    result += STROKA[i]
    if i < N - 1:
        result += " "

print(result)