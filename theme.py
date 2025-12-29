"""
Модуль theme.py

Призначення:
- Визначення тематики тексту за словником ключових слів
- Обробка тексту для аналізу
- Видалення пунктуації та стоп-слів
- Стемінг слів

"""

import nltk
import string
import re

#Завантаження необхідних ресурсів NLTK
#nltk.download('gutenberg')
#nltk.download('stopwords')
#nltk.download("punkt")

from nltk.corpus import*
from nltk import FreqDist
from nltk.stem import PorterStemmer

#Словник ймовірних тематик
THEMES = {
     "Travel / Tourism": [
        "travel", "tourism", "tourist", "trip", "journey", "route",
        "itinerary", "destination", "guide", "guiding",
        "hiking", "trek", "trekking", "camp", "camping",
        "adventure", "explore", "exploration", "backpack"
    ],

    "Technology / IT": [
        "technology", "tech", "software", "application", "app",
        "mobile", "system", "platform",
        "data", "analytics", "analysis",
        "navigation", "map", "mapping", "gps", "geolocation",
        "offline", "online", "cloud", "ai", "ml", "algorithm"
    ],

    "Security": [
        "safety", "security", "risk", "danger", "emergency",
        "rescue", "evacuation", "alert", "warning",
        "protection", "secure", "incident", "survival"
    ],
     
    "Farm / Agroculture": [
        "farm", "farming", "farmer", "agro", "agriculture",
        "crop", "harvest", "yield", "soil", "field",
        "wheat", "corn", "maize", "barley", "grain",
        "livestock", "cattle", "dairy", "irrigation",
        "fertilizer", "seed", "tractor", "machinery"
    ],
    "Bisnes / Work": [
        "business", "job", "work", "career", "employment",
        "company", "enterprise", "management", "manager",
        "market", "sales", "customer", "client",
        "income", "profit", "revenue", "investment",
        "finance", "contract", "deal", "startup",
        "project", "entrepreneur", "strategy"
    ]
}

#Визначення ймовірної тематики тексту та кількості співпадінь з кожною тематикою
def get_theme(text):
    score = dict()
    for key in THEMES.keys(): score[key] = 0
    for word in text:
        for key, value in THEMES.items():
            #раахуємо кількість співпадінь слів з кожною ймовірною тематику 
            if word in value:
                score[key] += 1
                
    #Визначаємо найбільщ ймовірну тематику тексту
    theme = max(score, key=score.get)
    theme = theme if score[theme] == 0 else "None"
    return theme, score

#Визначення найбільш популярних слів та їх частот
def get_topwords_freq(text, number_top):
    top_words = nltk.FreqDist(text).most_common(number_top)
    words = [word for word, freq in top_words]
    freq = [freq for word, freq in top_words]
    print(f"{number_top} найбільш вживаних слів:\n")
    for word, fq in top_words:
        print(word, " з частотою -", fq)
    return words, freq

#Очищення тексту від стоп-слів, пунктуації та приведення його до нижнього регістру
def clear_text(text):
    stop_words = set(stopwords.words("english"))
    text_without = [word for word in text if not word.lower() in stop_words]
    text_result = [word.lower() for word in text_without if not re.fullmatch('[' + string.punctuation + ']+', word)]
    return text_result

#Проведення cтемінгу тексту
def get_words_root(text):
    ps = PorterStemmer()
    root = list()
    for word in text:
        root.append(ps.stem(word))
    return root
            
            
        
