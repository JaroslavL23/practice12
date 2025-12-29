"""
Модуль visual.py

Призначення:
- Побудова стовпчастих діаграм частот слів
- Генерування та відображення хмари слів WordCloud

"""

import wordcloud
import matplotlib.pyplot as plt

from wordcloud import WordCloud


#Побудова стовпчастої діаграми
def get_topwords_bar(words, freq, title, size = (10, 5)):
    plt.figure(figsize=size)
    plt.bar(words, freq)
    plt.xlabel("Слова")
    plt.ylabel("Частоти")
    plt.title(title)
    plt.show()

#Побудова хмари слів
def get_wordcloud(text, fontsize):
    text_raw = " ".join(text)
    #Генеруємо хмару слів
    wordcloud = WordCloud(max_font_size=fontsize).generate(text_raw)
    plt.figure()
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.show()
    return wordcloud
