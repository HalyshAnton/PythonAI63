# from hint import give_hint, get_target_number

# імпорт з пакета
# import [пакет]
# import src.hint
from src.hint import get_target_number, give_hint


def get_user_number() -> int:
    """
    Просить користувача ввести число,
    Якщо користувач вводить не число то попереджає
    про це та просить повторити спробу

    :return:
       int -- число введене користувачем
    """
    while True:
        num = input("Введіть число: ")

        if not num.isdigit():
            print("Ви ввели не число")
            continue

        return int(num)


def main() -> None:
    """
    Основна функція яка запускає гру Вгадай число

    * генерує випадкове число
    * запитує користувача його варінти та дає підказки

    гра закінчується коли користувач вгадав число
    """
    target_num = get_target_number()
    print(f"{target_num = }")

    while True:
        user_num = get_user_number()

        is_win = give_hint(target_num, user_num)

        if is_win:
            print("Вітаю ви вгадали")
            break


if __name__ == "__main__":
    main()
