#Словари и хеш-таблицы
# book={"Название": "Маленький принц", "Автор": "Антуан", "Стр": 100
#      } #Создание и заполнения словоря(хеш-таблицы)
# print(book)
# print(book["Название"])
# print(book["Автор"])
# print(book["Стр"])
# #Добавление ключа и значение
# book["Год"]=1960
# print(book)
# car={"Компания": "BMW", "Модель": "BMW M5", "Год выпуска": 1985
#     }
# print(car)
# car["Цвет"]="Лазурный"
# print(car)
# print(type(car))
# grades_dict={1: "Ужасно", 2: " Очень плохо",  3: "Плохо",  4: "Можно лучше",  5: "средне", 6: "нормально", 7: "хорошо", 8: "привосходно", 9: "идеально", 10: "великолепно!"
#             }
# ocenka=int(input("Введите свою оценку: "))
# print(grades_dict[ocenka])
# #Удаление пары ключ/значение
# del grades_dict[1]
# print(grades_dict)
# del grades_dict[2]
# print(grades_dict)
# human={"name": "Gargamel", "fam": "Moshonsky", "years": 16, "prof": "moshonik"}
# del human["prof"]
# human["hobby"]="vzlom"
# print(human)
#Объеденение словарей
# info1={"Имя": "Саша", "Номер": "29445566", "Школа": "14"}
# info2={"Фамилия": "Петров", "Книги": ["Python", "C#"], "Школа": "67"}
#Вариант1
#info1.update(info2)
#print(info1)
#Вариант2
# info3=info1|info2
# print(info3)
human1={"name": "Gargamel", "fam": "Moshonsky"}
human2={"years": 16, "rost": "315"}
human1.update(human2)
print(human1)
human={"name": "Gargamel", "fam": "Moshonsky", "years": 16, "prof": "moshonik"}
#keys=human.keys()
#print(keys)
#Сохроняем ключи и сохраняем список
keys2=list(human.keys())
print(keys2)
if "name" in keys2:
    print(human["name"])
if "prof" in keys2:
    print(human["prof"])
else:
    print(human)