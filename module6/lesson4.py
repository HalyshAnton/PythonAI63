# змінювальний/незмінювальний тип даних


# salaries = [300, 700, 1500]
# #
# # for salary in salaries:
# #     salary += 200
# #     print(salary)
# #
# # print(salaries)
#
# # for i in range(len(salaries)):
# #     salaries[i] += 200
# #
# # print(salaries)


# видалення елементів в циклі

# items = ["молоко", "сир", "хліб", "червона ікра", "чай"]
#
# # видалити товари які менеші за 6 літер
#
# # список який фігурує в циклі for, в ньому краще не змінювати кількість елементів
# for item in items:
#     if len(item) < 6:
#         items.remove(item)
#
# print(items)

# нескінченний цикл
# for item in items:
#     items.append("банан")
#     print(item)


# # правильний спосіб -- створити новий список
#
# long_items = []
#
# for item in items:
#     if len(item) >= 6:
#         long_items.append(item)
#
# print(long_items)


# списки рядків

# # підказка пайчорму щодо типів даних
# # : list[тип даних елементів]
# words: list[str] = []
#
# words.append("кіт")
#
# # перевести всі слова у верхній регістр
#
# for i in range(len(words)):
#     words[i] = words[i].upper()
#
# print(words)

# # ввести назви товарів через кому
#
# items = input("Введіть назви товарів через кому: ")
#
# print(items)
#
# # нарізати рядок на елементи по певному роздільник(кома)
# items = items.split(", ")
#
# print(items)


# # сортування
#
# nums = [10, 2, 5, 1]
#
# nums.sort()
#
# print(nums)
#
# items = ["молоко", "сир", "хліб", "червона ікра", "чай"]
#
# items.sort()  # в алфавітному порядку(враховує регістр)
#
# print(items)

# lower vs islower

# word = "Чай"
#
# lower_word = word.islower()
#
# print(lower_word)


# # Є два списки: назви місяців та зарплата співробітника.
# # Користувач вводить назву місяця. Ввиведіть зарплату
# # за цей місяць

months = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]

salaries = [800, 900, 900, 1000, 1100, 1200, 1200, 1000, 900, 700, 800, 800]


# отримати назву місяця

while True:
    month = input("Введіть назву місяця: ")

    if month == "END":
        break

    # перевірки

    # назва місяця з малої літери
    month = month.capitalize()  # робить першу літеру великою, решту малими

    # введе повну назву місяця
    month = month[:3]

    # неправильне слово
    if month not in months:
        print("невідомий місяць")
        continue

    # отримати індекс цього місяця
    ind = months.index(month)

    # print(ind)

    # отримуємо зарплату
    salary = salaries[ind]

    print(f"зарплата за {month} склала {salary} доларів")
