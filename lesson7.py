# age=17
# if age > 16:
#     print("Вы можете играть")
# else:
#     print("Вы не можете играть")
# login=input("Введите логин: ")
# password=input("Введите пароль: ")
# password2=input("Введите пароль ещё раз: ")
# if password == password2:
#     print("Успешный вход!")
# else:
#     print("Неверный пароль!")
# age=int(input("Ведите свой возраст: "))
# if age<12:
#     print("Вы не допущены")
# else:
#     if age>=18:
#         print("Вы допущены, ваша котегория взрослая")
#     else:
#         print("Вы допущены, ваша котегория подростковая")
#         if age>=50:
#             print("Вы допущены, ваша котегория возростная")
#         else:
#             print("Вы допущены, ваша котегория подростковая")
# age=int(input("Ведите свой возраст: "))
# if age<12:
#     print("Вы не допущены")
# elif age<=17:
#     print("Подростковая котегория")
# elif age <= 50:
#     print("Взрослая котегория")
# else:
#     print("Возростная")
# num1=float(input("введите 1-ое число: "))
# oper=input("Введите оператор: ")
# num2=float(input("введите 2-ое число: "))
# if oper=="+":
#     print(num1+num2)
# elif oper=="-":
#     print(num1-num2)
# elif oper=="*":
#     print(num1*num2)
# elif oper=="/":
#     if num2==0:
#         print("На 0 делать нельзя")
#     else:
#         print(num1/num2)
# elif oper=="^":
#     print(num1**num2)
# age=int(input("Введите возраст"))
# height=int(input("Введите размер"))
# if age>12 and height>=150:
#     print("Вы не проходите")
# else:
#     print("Вы Проходите")
# cls=int(input("Введит класс: "))
# rost=int(input("Введите свой рост: "))
# if cls>=7 and cls<=11 or rost>=150 and rost<=300:
#     print("Вы проходите")
# else:
#     print("Вы не проходите")
# products_lst=input("Введите продукты: ").split(", ")
# new_prod=input("Введите новый продукт: ")
# if new_prod in products_lst:
#     print(f"{new_prod} есть в списке")
# else:
#     products_lst.append(new_prod)
# print("Список:", products_lst)
while(True):
    print("━━━━━Автомат━━━━━")
    print("┃шоколадка - 3руб┃")
    print("┃чипсы - 2руб    ┃")
    print("┃батончик - 1руб ┃")
    print("┃кола - 2руб     ┃")
    chok_price=3
    chips_price=2
    batoncik_price=1
    cola_price=2
    print("━━━━━━━━━━━━━━━━━━")
    chosen_prod=input("Введите первую букву товара который хотите купить: ")
    if chosen_prod=="ш":
        print("Стоимость", chok_price)
        money=int(input("Рублей дано: "))
        if money<chok_price:
            print("Недостаточно средств❌")
        elif money>chok_price:
            print("Сдача: ", money-chok_price, "🪙")
        else:
            print("Вы купили шоколадку✅")
    if chosen_prod=="ч":
        print("Стоимость", chips_price)
        money=int(input("Рублей дано: "))
        if money<chips_price:
            print("Недостаточно средств❌")
        elif money>chips_price:
            print("Сдача: ", money-chips_price, "🪙")
        else:
            print("Вы купили чипсы✅")
    if chosen_prod=="б":
        print("Стоимость", batoncik_price)
        money=int(input("Рублей дано: "))
        if money<batoncik_price:
            print("Недостаточно средств❌")
        elif money>batoncik_price:
            print("Сдача: ", money-batoncik_price, "🪙")
        else:
            print("Вы купили батончик✅")
    if chosen_prod=="к":
        print("Стоимость", cola_price)
        money=int(input("Рублей дано: "))
        if money<cola_price:
            print("Недостаточно средств❌")
        elif money>cola_price:
            print("Сдача: ", money-cola_price, "🪙")
        else:
            print("Вы купили колу✅")
    else:
        print(f"Ошибка! Товара на букву {chosen_prod} не найдено ")