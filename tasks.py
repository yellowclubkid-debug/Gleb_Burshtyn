# print(5%10) #остаток от деления
# number=int(input("Введите число: "))
# number2=number%2
# if number2==0:
#     print("Число чётное")
# else:
#     print("Число не чётное")
# num=int(input("Введите число: "))
# if num >= 0 and str(num) == str(num)[::-1]:
#     print("Это палиндром")
# else:
#     print("Это не палиндром")
# rost1=int(input("Введи свой рост: "))
# rost2=int(input("Введи рост своего друга: "))
# if rost1>rost2:
#     print("Твой рост больше, True")
# elif rost1==rost2:
#     print("Вы одинаковые")
# else:
#     print("Твой друг выше, False")
# print("Игра камень, ножницы, бумага")
# name1=input("Имя Игрока1: ")
# name2=input("Имя Игрока2: ")
# player1 = input(f"{name1}, введите ход: ").lower()
# player2 = input(f"{name2}, введите ход: ").lower()
# if ((player1=="ножницы" and player2=="бумага") or
#     (player1=="бумага" and player2=="камень") or
#     (player1=="камень" and player2=="ножницы")):
#     print(f"Выйграл {name1}")
# elif ((player1=="бумага" and player2=="ножницы") or
#     (player1=="камень" and player2=="бумага") or
#     (player1=="ножницы" and player2=="камень")):
#     print(f"Выйграл {name2}")
# elif ((player1=="бумага" and player2=="бумага") or
#     (player1=="ножницы" and player2=="ножницы") or
#     (player1=="камень" and player2=="камень")):
#     print("Ничья!")
# else:
# #     print("Ошибка!")
# arr=[1,2,3,4]
# sum=arr[0] + arr[1] + arr[2] + arr[3]
# print(f"Сумма: {sum}")
# tasks=input("Введите список дел: ").split(", ")
# print(tasks)
# action_to_remove=input("Введите дело которое хотите удалить: ")
# tasks.remove(action_to_remove)
# print(tasks)
# index_action=int(input("Введите индекс: "))
# tasks.pop(index_action)
# print(tasks)
# tasks_append=input("Введите дело которое забыли добавить: ")
# tasks.append(tasks_append)
# print(tasks)
words=input("Введите слова: ").split(", ")
print(words)
if len(words)==4:
    word=words[0][0]+words[1][0]+words[2][0]+words[3][0]
    print(f"Получилось слово: {word}")
else:
    print("Ошибка: неверное количество")