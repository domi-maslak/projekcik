import nltk
from nltk.corpus import movie_reviews
from nltk.classify import NaiveBayesClassifier
from nltk.classify.util import accuracy

# Pobranie zbioru danych
nltk.download('movie_reviews')

# Funkcja do ekstrakcji cech
def extract_features(words)
    return {word True for word in words}

# Przygotowanie danych
documents = [
    (list(movie_reviews.words(fileid)), category)
    for category in movie_reviews.categories()
    for fileid in movie_reviews.fileids(category)
]
# Podział na dane treningowe i testowe
train_data = [(extract_features(doc), category) for doc, category in documents[1600]]
test_data = [(extract_features(doc), category) for doc, category in documents[1600]]

# Trenowanie klasyfikatora
classifier = NaiveBayesClassifier.train(train_data)

# Ocena modelu
print(fDokładność modelu {accuracy(classifier, test_data)  100.2f}%)

# Przykład klasyfikacji nowego tekstu
new_review = This movie was awful.
features = extract_features(new_review.split())
print(fSentyment {classifier.classify(features)})

# Najbardziej informatywne cechy
classifier.show_most_informative_features(10)