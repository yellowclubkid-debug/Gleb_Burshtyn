#Циклы
# a=0  #!!! счётчик
# while a<5:
#     print(a)
#     a+=1 #увеличиваем счётчик
# number=int(input("введи число на которое будет таблица: "))
# a=0
# while a<11:
#     print(f"{number}*5={a*number}")
#     a+=1
# pen_price=float(input("введи кол-во ручек: "))
# pen_amount=float(input("введите стоимоть ручек: "))
# a=0
# while pen_amount<11:
#     print(pen_price * pen_amount)
#     pen_amount += 1
# goal=input("Сколько денег вы положите в копилку: ")
# goal_price=float(input("Введите стоимость цели: "))
# balance=0
# while balance<goal_price:
#     money=float(input("сколько денег вы внесли в копилку: "))
#     balance += money
#     print(f"Текущий баланс {balance}")
#     if balance < goal_price:
#         print(f"Осталось покопить: {goal_price-balance}")
#continue
# a=0
# while a<101:
#     a+=1
#     if a % 2!=0:
#         continue
#     print(a)
# score_lst=[]
# while len(score_lst) < 5:
#     score=int(input("Введите оценку: "))
#     if score <0 or score > 10:
#         continue
#     score_lst.append(score)
#     print(score_lst)
# # print(f"Итоговый список: {score_lst}")
# names_lst=input("Введите имя человека: ").split()
# name=input("Введите имя из списка индекс которого вы хотите найти: ")
# count=0
# while count<len(names_lst):
#     print(names_lst[count])
#     if name.lower()==names_lst[count].lower():
#         print(f"Имя: {names_lst[count]} Индекс: {count}")
#         break
#     count+=1
#for a in range(5):
#    print(a)
# for i in range(0,21,2):
#     print(i)
# rl=range(3,10)
# print(list(rl))
# names=['Андрей', 'Алексей', 'Александр']
# for i in names:
#     print(i)
# for i in range(3):
#     print(names[i])
# num=int(input("Введите число:"))
# sum=0
# for i in range(1, num+1):
#     print(i)
#     sum+=i
# print("Сумма: ", sum)
num=int(input("Введите любое натуральное число до 100"))
for  i in range(1, num+1):
    if num % i == 0:
        print(i)