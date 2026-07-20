import json
import string

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------------------------------
# Load FAQ Dataset
# ---------------------------------------

with open("faq_data.json", "r", encoding="utf-8") as file:
    faq_data = json.load(file)

questions = [item["question"] for item in faq_data]
answers = [item["answer"] for item in faq_data]

# ---------------------------------------
# Download NLTK Resources
# ---------------------------------------

try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

try:
    nltk.data.find("corpora/stopwords")
except LookupError:
    nltk.download("stopwords")

# ---------------------------------------
# Stopwords
# ---------------------------------------

stop_words = set(stopwords.words("english"))

# ---------------------------------------
# Text Preprocessing Function
# ---------------------------------------

def preprocess_text(text):

    text = text.lower()

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    tokens = word_tokenize(text)

    filtered_tokens = [
        word for word in tokens
        if word not in stop_words
    ]

    return " ".join(filtered_tokens)

# ---------------------------------------
# Preprocess All Questions
# ---------------------------------------

processed_questions = [
    preprocess_text(question)
    for question in questions
]

# ---------------------------------------
# TF-IDF Vectorizer
# ---------------------------------------

vectorizer = TfidfVectorizer()

question_vectors = vectorizer.fit_transform(processed_questions)

# ---------------------------------------
# Chatbot Function
# ---------------------------------------

def get_answer(user_question):

    processed_input = preprocess_text(user_question)

    input_vector = vectorizer.transform([processed_input])

    similarity = cosine_similarity(
        input_vector,
        question_vectors
    )

    best_match_index = similarity.argmax()

    best_score = similarity[0][best_match_index]

    if best_score < 0.25:
        return (
            "I'm sorry, I couldn't find a suitable answer for that question."
        )

    return answers[best_match_index]