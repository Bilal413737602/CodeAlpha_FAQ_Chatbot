# 🤖 AI FAQ Chatbot

An AI-powered FAQ Chatbot developed using **Python**, **Streamlit**, **Natural Language Processing (NLP)**, and **Machine Learning** techniques. This project was created as part of the **CodeAlpha Artificial Intelligence Internship**.

The chatbot answers frequently asked questions by finding the most relevant question in its knowledge base using **TF-IDF Vectorization** and **Cosine Similarity**, providing users with accurate and intelligent responses.

---

## 📌 Features

- 💬 Interactive chatbot interface built with Streamlit
- 🧠 NLP-based text preprocessing using NLTK
- 📖 FAQ knowledge base stored in JSON format
- 🔍 Intelligent question matching using TF-IDF Vectorization
- 📊 Cosine Similarity for finding the most relevant FAQ
- ⚡ Fast and lightweight implementation
- 🛡️ Handles unknown questions with a fallback response

---

## 🛠️ Technologies Used

- Python
- Streamlit
- NLTK
- Scikit-learn
- NumPy
- JSON

---

## 📂 Project Structure

```text
FAQChatbot/
│
├── app.py
├── chatbot.py
├── faq_data.json
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ How It Works

1. The chatbot loads the FAQ dataset from a JSON file.
2. Each question is preprocessed using NLP techniques such as:
   - Lowercasing
   - Punctuation removal
   - Stopword removal
3. The processed questions are converted into numerical vectors using **TF-IDF Vectorization**.
4. When the user enters a question, it is preprocessed in the same way.
5. **Cosine Similarity** compares the user's question with all stored FAQs.
6. The chatbot returns the answer corresponding to the most similar question.
7. If no suitable match is found, a default response is displayed.

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/Bilal413737602/CodeAlpha_FAQ_Chatbot.git
```

Move into the project folder:

```bash
cd CodeAlpha_FAQ_Chatbot
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 📸 Application Preview

> Add a screenshot of your chatbot here.

Example:

```markdown
![Chatbot Screenshot](images/chatbot.png)
```

Create an **images** folder in your project and place your screenshot inside it.

---

## 🎯 Future Improvements

- Chat history support
- Voice input
- Text-to-Speech responses
- Multiple FAQ categories
- Database integration
- AI-powered semantic search using sentence embeddings

---

## 👨‍💻 Author

**Bilal Shafique**

BS Computer Science Student  
COMSATS University Islamabad 

GitHub: https://github.com/Bilal413737602

---
