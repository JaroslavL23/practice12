import nltk

#імпорт користувацьких модулей
import theme 
import visual

#Завантаження необхідних ресурсів NLTK
#nltk.download('gutenberg') 
#nltk.download('stopwords')
#nltk.download("punkt")

from nltk.corpus import*

#функція зчитування файлу з заданою назвою
def read_to(title):
    file_name = input(title)
    try:
        #Відкриваємо заданий файл для зчитування
        with open(f"{file_name}", "r") as File:
            text = File.read()
            print(f"Файл {file_name} зчитан")
        return text
            
    except:
        #Обробка помилок відкриття/зчитування файлу
        print(f"Помилка відкриття/зчитування файлу {file_name}!")
        return "None"

#Функція діалогу збереження Хмари слів у файл формату png
def save_img_dialog(wc):
    name = input("Зберегти отриману Хмару Слів у файл(y/n)? ").lower()
        
    if name != "n":
        try:
            #Збереження хмари слів під заданою назвою файлу у форматі png
            name = input("Введіть назву файлу: ")
            wc.to_file(f"{name}.png")
            print(f"\nХмару слів збережено у файл {name}.png")

        except:
            #Обробка помилки створення файлу .png
            print(f"\nПомилка збереження файлу {name}.png!")

            
#Очікування вводу назви файла та його зчитування у змінну text
text = read_to("Введіть назву файла з розширенням: ")

#Обробка помилки зчитування чи відсутнього тексту
if text == "None":
    quit(-1)
if not text:
    print("Файл пустий!")
    quit(1)

#токенізація отриманого тексту
text = nltk.word_tokenize(text)


#Функція діалогу вибору дії
def menu():
    print("\nВиберіть дію:\n")
    print("Аналіз тексту без попердньої обробки -> 1 <-")
    print("Аналіз тексту з попередньою обробки -> 2 <-")
    print("Визначити ймовірну тиматику тексту -> 3 <-")
    print("Вивести Хмару слів без попердньої обробки тексту -> 4 <-")
    print("Вивести Хмару слів з попередньою обробкою тексту -> 5 <-")
    print("Завантажити інший текстовий файл тексту -> 6 <-")
    print("Вихід -> 7 <-")
    choice = int(input())
    print()
    return choice

choice = 0
choice = menu()

while choice != 7:
    
    if choice == 1:
        #Отримання 10 найбільш вживаних слів
        words, freq = theme.get_topwords_freq(text, 10)
        #Побудова стовпчастої діаграми
        visual.get_topwords_bar(words, freq, "Найбільш вживані слова тексту")
        #th, sc = theme.get_theme(text)
        #th = max(sc, key=sc.get)
        
    elif choice == 2:
        #Видалення стоп-слів й пунктуації з тексту та приведення до одного регістру
        text_clear = theme.clear_text(text)
        #Отримання 10 найбільш вживаних слів без стоп-слів та пунктуації
        words,  freq = theme.get_topwords_freq(text_clear, 10)
        #Побудова стовпчастої діаграми
        visual.get_topwords_bar(words, freq,
            "Найбільш вживані слова тексту без стоп-слів та пунктуації", (15, 5))
        
    elif choice == 3:
        #Видалення стоп-слів й пунктуації з тексту та приведення до одного регістру
        text_clear = theme.clear_text(text)
        #Отримання ймовірної теми та кількість співпадінь для кожної теметики тексту
        th, sc = theme.get_theme(text_clear)
        #проведення стемінгу
        root = theme.get_words_root(text_clear)
        #Отримання ймовірної теми та кількість співпадінь для кожної тематики тексту після стемінгу
        th2, sc2 = theme.get_theme(root)
        #Сумуємо кількості співпадінь до стемінгу та після 
        for key, value in sc.items():
            sc[key] += sc2[key]
        #Визначаємо ймовірну тематика за найбільшою кількостю співпадінь з певною тематикою
        #та виводимо її на екран
        th = max(sc, key=sc.get)
        print("Ймовірна тематика тексту", th)

    elif choice == 4:
        #Побудова хмари слів
        wc = visual.get_wordcloud(text, 45)
        #Запуск діалогу збереження Хмари слів
        save_img_dialog(wc)
            
    elif choice == 5:
        #Видалення стоп-слів й пунктуації з тексту та приведення до одного регістру
        text_clear = theme.clear_text(text)
        #Побудова хмари слів
        wc = visual.get_wordcloud(text_clear, 45)
        #Запуск діалогу збереження Хмари слів
        save_img_dialog(wc)
            
    elif choice == 6:
        #Очікування вводу назви іншого файла та його зчитування у змінну res
        res = read_to("Введіть назву іншого файлу для зчитування: ")

        #Перевірка результату зчитування
        if res == "None":
            quit(-2)
        if not res:
            print("\nФайл пустий! Дані не зчитано")
        else:
            #токенізація зчитаного тексту
            text = nltk.word_tokenize(res)
        
    elif choice == 7:
        quit(0)

    else:
        print("\nНе вірна команда. Спробуйте знову!")
        
    choice = menu()
