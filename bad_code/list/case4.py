words = input("Введіть слова через пробіл: ")

emails = []

for word in words:
    email = word.append("@gmail.com")
    emails.append(email)

for email in range(len(emails)):
    print(email)
