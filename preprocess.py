import re

stops = {"the", "is", "in", "at", "of", "on", "and", "a", "to", "can", "you", "me", "about", "find", "search", "show", "word"}

def preprocess(text):
    text = text.lower()
    clean_text = re.sub(r'[^\w\s]', ' ', text)
    words = clean_text.split()

    filter_words = [word for word in words if word not in stops]

    return filter_words