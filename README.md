# 🤖 AI Chatbot with NLP
### CodTech Internship - Task 3

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![NLTK](https://img.shields.io/badge/NLP-NLTK-green.svg)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen.svg)

---

## 📌 Project Overview

This is an AI-powered chatbot built using **Python** and **Natural Language Processing (NLP)** techniques with the **NLTK library**. The chatbot can understand user queries and respond intelligently using pattern matching and text preprocessing.

---

## 🏢 Internship Details

| Field        | Details                        |
|--------------|-------------------------------|
| Company      | CodTech IT Solutions           |
| Task         | Task 3 - AI Chatbot with NLP  |
| Deliverable  | Python Script + Working Chatbot|
| Technology   | Python, NLTK, NLP              |

---

## ✨ Features

- 🧠 Natural Language Processing using NLTK
- 💬 Responds to greetings, questions, and general queries
- 📂 Intent-based response system via JSON
- 🔤 Lemmatization for better word matching
- 🎯 40% threshold matching for accurate responses
- 🔄 Easily extendable by adding new intents
- 🖥️ Simple command-line interface

---

## 🗂️ Project Structure
```
ai-chatbot-nlp/
│
├── chatbot.py        # Main chatbot script
├── intents.json      # Intent patterns and responses
├── README.md         # Project documentation
└── .gitignore        # Git ignore file
```

---

## 🛠️ Technologies Used

- **Python 3.8+**
- **NLTK** - Natural Language Toolkit
- **NumPy** - Numerical processing
- **JSON** - Storing intents and responses

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/ai-chatbot-nlp.git
cd ai-chatbot-nlp
```

### 2. Install Required Libraries
```bash
pip install nltk numpy
```

### 3. Run the Chatbot
```bash
python chatbot.py
```

---

## 💬 Sample Conversation
```
==================================================
       🤖 AI CHATBOT WITH NLP
       CodTech Internship - Task 3
==================================================

You: Hello
ChatBot: Hi there! What can I do for you?

You: How are you
ChatBot: I'm doing great, thanks for asking!

You: How to apply for jobs
ChatBot: To apply for jobs: 1) Update your resume
         2) Search on LinkedIn or Indeed
         3) Write a cover letter
         4) Apply online
         5) Prepare for interviews!

You: Tell me a joke
ChatBot: Why don't scientists trust atoms?
         Because they make up everything!

You: What is NLP
ChatBot: NLP stands for Natural Language Processing —
         it helps computers understand human language!

You: Bye
ChatBot: Goodbye! Have a great day! 👋
```

---

## 🧠 How It Works

1. **User Input** → User types a message
2. **Tokenization** → NLTK splits text into words
3. **Lemmatization** → Words are reduced to root form
4. **Pattern Matching** → Input is compared with known patterns
5. **Intent Detection** → Best matching intent is found
6. **Response** → A random response from that intent is returned

---

## 📚 Supported Topics

| Topic | Example Query |
|-------|--------------|
| Greeting | "Hello", "Hi", "Hey" |
| How are you | "How are you", "How r u" |
| Job Apply | "How to apply for jobs" |
| Resume Tips | "How to make a resume" |
| Interview Tips | "Interview preparation tips" |
| Python Info | "What is Python" |
| NLP Info | "What is NLP" |
| Jokes | "Tell me a joke" |
| Motivation | "Motivate me", "I feel sad" |
| Downloads | "Open download files" |
| Goodbye | "Bye", "Exit" |

---

## ➕ How to Add New Topics

Simply open `intents.json` and add a new intent block:
```json
{
  "tag": "your_topic",
  "patterns": [
    "Your question here",
    "Another way to ask"
  ],
  "responses": [
    "Your answer here",
    "Another possible answer"
  ]
}
```

No changes needed in `chatbot.py`!

---

## 🚀 Future Improvements

- [ ] Add GUI using Tkinter or Flask
- [ ] Integrate with deep learning (TensorFlow/PyTorch)
- [ ] Add voice input/output
- [ ] Connect to live APIs (weather, news)
- [ ] Deploy as a web chatbot

---

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If you found this helpful, please give it a star on GitHub!
