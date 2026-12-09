import random


def show_options():
    pass


def show_playlist(playlist):
    pass


def get_song():
    pass


def add_song(playlist, song):
    pass


def remove_song(playlist, song):
    pass


def find_songs(playlist, part):
    pass


def shuffle_playlist(playlist):
    """Перемішує плейлист на місці."""
    random.shuffle(playlist)
    print("Плейлист перемішано")


playlist = []

while True:
    show_options()
    choice = input("Оберіть опцію: ").strip()

    # TODO: основна частина програми
