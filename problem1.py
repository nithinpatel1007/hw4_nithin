import spacy

# Load English model
nlp = spacy.load("en_core_web_sm")

# Input text
text = "John enjoys playing football while Mary loves reading books in the library."

# Process text
doc = nlp(text)

# Filter: keep only nouns and verbs, remove stopwords, apply lemmatization
filtered_tokens = [
    token.lemma_ for token in doc
    if token.pos_ in {"NOUN", "VERB"} and not token.is_stop
]

print("Filtered Tokens:", filtered_tokens)
