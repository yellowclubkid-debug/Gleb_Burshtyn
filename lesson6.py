#Списки и методы списков
# names1='Саша, Артём, Ева, Глеб, Милана' #str(строка)
# names2='Саша', 'Артём', 'Ева', 'Глеб', 'Милана' #tuple(кортеж). Не изменяемый список
# names3=['Саша', 'Артём', 'Ева', 'Глеб', 'Милана'] #list(список)
# print(names1)
# print(type(names1))
# print(names2)
# print(type(names2))
# print(names3)
# print(type(names3))
# user_info=['Gargamel', 67, 148.8, True]
# print(user_info)
# print(type(user_info[0]))
# s='hello'
# print(list(s))
#Индексы, срезы, шаги
# names1='Саша, Артём, Ева, Глеб, Милана' #str(строка)
# print(names[0]) #Первое имя
# print(names[-1]) #Последнее имя
# print(names[0:3]) #срез
# print(names[::2]) #Шаг
#Методы списков
# products="хлеб, молоко, рис, гречка, масло, чай"
# print(products)
# print(products.split( )) #Список создаётся из строки, разделителем служит знак пробела
# print(products.split(" , "))
# print(products.split(", "))
# print(products)
# products_lst=products.split(" , ")
# info="Гаргамель, Безфамильный, 2067, +671488"
# info=info.split(" ")
# name=info[0]
# surname=info[1]
# year=info[2]
# phone=info[3]
# print(name, surname, year, phone)
# info=input("Введите имя, кол-во балов и предмет: ").split(" ")
# name, balls, lessons=info
# print(name, balls, lessons)
# #a,b = 1,2
# #print(a, b)
#Методы списков
# print(marks)
# marks.append(10) #доюовляет элемент в конец списка
# print(marks)
# marks.remove(7)
# print(marks) #Удаляет по значению
# names=input("Введите имена: ").split()
# print(names)
# new_student=input("Введите нового")
# names.append(new_student)
# del_student=input("Кого удалить")
# names.remove(del_student)
# print(names)
# players=input("Введите 5 игроков: ").split()
# print(players)
# new_player=input("Введите нового: ")
# players.append(new_player)
# del_player=input("Кого удалить: ")
# players.remove(del_player)
# print(players)
# marks.pop(-1) #Удаление элемента по индексу
# print(marks)
# first_mark=marks.pop(0) #Удаяет из списка и сохраняет в переменную
# print(first_mark)
# print(marks)
# marks=[4, 8, 5, 3, 8]
# marks.insert(4,2) #Добовляет значения по индексу
# print(marks)
# print(marks.index(8))
# print(marks.index(8,2))
# print(marks.index(8, len(marks))//2) #делит без остатка
# grades=marks.copy()
# marks.clear() #удаляет элемент списка
# print(marks)
# print(grades)
products_lst=input("Введите продукты: ").split()
# print(products_lst)
# print(products_lst[0])
# print(products_lst[-1])
# print(products_lst[0:len(products_lst)//2])
# print(products_lst[::3])
# print(products_lst[::-1])
# new=input("Введите продукт: ")
# products_lst.append(new)
# print(products_lst)
# del_prod=input("Введите купленный продукт: ")
# products_lst.remove(del_prod)
# print(products_lst)
# missing_prod=products_lst.pop()
# print(products_lst)
new=input("Введите новый продукт: ")
products_lst.insert(0,new)
print(products_lst)
prod1=input("Введите название продукта: ")
index=products_lst.index(prod1)
print(index)
new_products_list=products_lst.copy
products_lst.clear
print(products_lst)
print(products_lst)
print(new_products_list)

