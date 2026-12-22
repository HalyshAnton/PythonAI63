# модуль для привітання з користувачем


def greet(name: str) -> None:
    print("greet from module greeting")
    print(f"Hello {name}")


def greet_guests(guests: list[str]) -> None:
    print("Start greeting")
    for guest in guests:
        print(f"Hello {guest}")


# протестувати написані функції

# перевірка чи запускається файл не як модуль
if __name__ == "__main__":
    greet("Anton")
    greet("Mary")

    users = ["Anton", "Oksana", "Vasyl"]
    greet_guests(users)
