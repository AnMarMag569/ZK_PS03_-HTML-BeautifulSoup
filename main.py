import requests
from bs4 import BeautifulSoup
from googletrans import Translator


# Создаём функцию, которая будет получать информацию
def get_english_words():
    url = "https://randomword.com/"
    try:
        response = requests.get(url)

        # Создаём объект Soup
        soup = BeautifulSoup(response.content, "html.parser")
        # Создаем объект  Translator
        translator = Translator()
        # Получаем слово на английском. text.strip удаляет все пробелы из результата
        english_words = soup.find("div", id="random_word").text.strip()
        # Получаем перевод слова на русский :
        russian_words = translator.translate(english_words, src="en", dest="ru").text
        # Получаем описание слова на английском
        word_definition = soup.find("div", id="random_word_definition").text.strip()
        # Получаем описание слова на русcком
        word_definition_rus = translator.translate(word_definition, src="en", dest="ru").text
        # Чтобы программа возвращала словарь
        return {
            "english_words": english_words,
            "word_definition": word_definition,
            "russian_words": russian_words,
            "word_definition_rus": word_definition_rus
        }
    # Функция, которая сообщит об ошибке, но не остановит программу
    except:
        print("Произошла ошибка")


# Создаём функцию, которая будет делать саму игру
def word_game():
    print("\n\n          ДОБРО ПОЖАЛОВАТЬ В ИГРУ !!!\n")
    while True:
        # Создаём функцию, чтобы использовать результат функции-словаря
        word_dict = get_english_words()
        word = word_dict.get("russian_words")
        word_definition_rus = word_dict.get("word_definition_rus")

        # Начинаем игру
        print(f"\n Значение слова :  {word_definition_rus}\n")
        user = input("Что это за слово? :  ")
        if user == word:
            print("Все верно!")
        else:
            print(f"\n Ответ неверный, было загадано это слово : {word}\n")

        # Создаём возможность закончить игру
        play_again = input("Хотите сыграть еще раз? y/n :  ")
        if play_again != "y":
            print("\n        СПАСИБО ЗА ИГРУ !!!")
            break


word_game()