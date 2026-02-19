# ============================================================
#   AI CHATBOT WITH NLP - CODTECH INTERNSHIP TASK 3
#   Built using Python + NLTK
# ============================================================

import nltk
import json
import random
import numpy as np
from nltk.stem import WordNetLemmatizer

# ── Download required NLTK data ───────────────────────────────
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('punkt_tab')
nltk.download('omw-1.4')

# ── Initialize Lemmatizer ─────────────────────────────────────
lemmatizer = WordNetLemmatizer()

# ── Load intents from JSON file ───────────────────────────────
try:
    with open("intents.json", "r") as f:
        intents = json.load(f)
    print("✅ Intents loaded successfully!\n")
except FileNotFoundError:
    print("❌ ERROR: intents.json file not found!")
    exit()

# ── Preprocess all patterns ───────────────────────────────────
all_words = []
all_tags = []
word_tag_pairs = []
ignore_chars = ["?", "!", ".", ",", "'", "-"]

for intent in intents["intents"]:
    tag = intent["tag"]
    if tag not in all_tags and tag != "unknown":
        all_tags.append(tag)

    for pattern in intent["patterns"]:
        tokens = nltk.word_tokenize(pattern.lower())
        cleaned = [lemmatizer.lemmatize(w) for w in tokens if w not in ignore_chars]
        all_words.extend(cleaned)
        word_tag_pairs.append((cleaned, tag))

all_words = sorted(set(all_words))
all_tags = sorted(set(all_tags))

# ── Bag of Words ──────────────────────────────────────────────
def bag_of_words(sentence):
    tokens = nltk.word_tokenize(sentence.lower())
    lemmatized = [lemmatizer.lemmatize(w) for w in tokens if w not in ignore_chars]
    bag = [1 if w in lemmatized else 0 for w in all_words]
    return np.array(bag), lemmatized

# ── Predict Intent ────────────────────────────────────────────
def predict_intent(sentence):
    _, sentence_words = bag_of_words(sentence)
    scores = {}

    for intent in intents["intents"]:
        tag = intent["tag"]
        if tag == "unknown":
            continue

        best_score = 0
        for pattern in intent["patterns"]:
            tokens = nltk.word_tokenize(pattern.lower())
            pattern_words = [lemmatizer.lemmatize(w) for w in tokens if w not in ignore_chars]

            if len(pattern_words) == 0:
                continue

            matches = sum(1 for w in pattern_words if w in sentence_words)
            ratio = matches / len(pattern_words)

            if ratio > best_score:
                best_score = ratio

        scores[tag] = best_score

    if not scores:
        return "unknown"

    best_tag = max(scores, key=scores.get)

    # Threshold: at least 40% match required
    if scores[best_tag] < 0.4:
        return "unknown"

    return best_tag

# ── Get Response ──────────────────────────────────────────────
def get_response(tag):
    for intent in intents["intents"]:
        if intent["tag"] == tag:
            return random.choice(intent["responses"])
    return "I'm not sure how to respond to that!"

# ── Display Welcome Banner ────────────────────────────────────
def show_banner():
    print("=" * 50)
    print("       🤖 AI CHATBOT WITH NLP")
    print("       CODTECH Internship - Task 3")
    print("=" * 50)
    print("Type your message and press Enter.")
    print("Type 'quit' or 'exit' to stop the chatbot.")
    print("=" * 50)
    print()

# ── Main Chat Loop ────────────────────────────────────────────
def chat():
    show_banner()

    while True:
        try:
            user_input = input("You: ").strip()
        except KeyboardInterrupt:
            print("\nChatBot: Goodbye! (Interrupted)")
            break

        # Check for empty input
        if not user_input:
            print("ChatBot: Please type something!\n")
            continue

        # Check for exit commands
        if user_input.lower() in ["quit", "exit", "bye", "goodbye"]:
            print("ChatBot: Goodbye! Have a great day! 👋\n")
            break

        # Predict and respond
        tag = predict_intent(user_input)
        response = get_response(tag)
        print(f"ChatBot: {response}\n")

# ── Entry Point ───────────────────────────────────────────────
if __name__ == "__main__":
    chat()