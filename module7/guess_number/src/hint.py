import random

import src.config as config


def give_hint(
    target_num: int,
    user_number: int,
) -> bool:
    """
    Порівнює число від користувача із загаданим комп'ютером
    та дає підказку більше або менше

    Також повертає результат чи користувач вгадав

    :param target_num: int -- число загадане комп'ютером
                            (див get_target_number)
    :param user_number: int -- число від користувача

    :return:
        bool -- True якщо користувач вгадав загадане число
    """

    if user_number > target_num:
        print(config.SMALLER)
        return False

    elif user_number < target_num:
        print(config.BIGGER)
        return False

    else:
        return True


def get_target_number() -> int:
    """
    Генерує випадкове число від config.LOWER_NUM до config.UPPER_NUM,
    яке повинен вгадати користувач у грі

    :return:
        int -- згенероване число
    """
    num = random.randint(config.LOWER_NUM, config.UPPER_NUM)
    return num
