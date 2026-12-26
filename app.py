
from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# FAQ dataset
faqs = [
    {
        "question": "What is Python?",
        "answer": "Python is a popular programming language used in AI, machine learning, web development and automation."
    },
    {
        "question": "What is artificial intelligence?",
        "answer": "Artificial Intelligence is a technology that enables machines to perform tasks that normally require human intelligence."
    },
    {
        "question": "What is machine learning?",
        "answer": "Machine Learning is a branch of AI that allows computers to learn patterns from data and make predictions."
    },
    {
        "question": "What is Flask?",
        "answer": "Flask is a lightweight Python web framework used to build web applications."
    },
    {
        "question": "What is HTML?",
        "answer": "HTML stands for HyperText Markup Language. It is used to create the structure of web pages."
    },
    {
        "question": "What is CSS?",
        "answer": "CSS stands for Cascading Style Sheets. It is used to style and design web pages."
    },
    {
        "question": "What is JavaScript?",
        "answer": "JavaScript is a programming language used to make websites interactive and dynamic."
    },
    {
        "question": "What is AI chatbot?",
        "answer": "An AI chatbot is a software application that communicates with users and provides answers to their questions."
    },
    {
        "question": "What is NLP?",
        "answer": "NLP stands for Natural Language Processing. It helps computers understand and process human language."
    },
    {
        "question": "What is a database?",
        "answer": "A database is an organized collection of information that can be stored, accessed and managed."
    },
    {
        "question": "What is machine learning used for?",
        "answer": "Machine learning is used for recommendations, prediction, fraud detection, image recognition and many other applications."
    },
    {
        "question": "How can I learn programming?",
        "answer": "Start with basic concepts, practise small programs daily, build projects and solve coding problems."
    },
    {
        "question": "What is data science?",
        "answer": "Data Science involves collecting, analysing and interpreting data to find useful insights."
    },
    {
        "question": "What is deep learning?",
        "answer": "Deep Learning is a part of machine learning that uses neural networks with multiple layers."
    },
    {
        "question": "What is computer vision?",
        "answer": "Computer Vision is a field of AI that enables computers to understand images and videos."
    }
]

# Prepare FAQ questions for NLP
questions = [faq["question"] for faq in faqs]

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    ngram_range=(1, 2)
)

faq_vectors = vectorizer.fit_transform(questions)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    user_question = data.get("question", "").strip()

    if not user_question:
        return jsonify({"answer": "Please enter a question."}), 400

    user_vector = vectorizer.transform([user_question])

    similarity_scores = cosine_similarity(
        user_vector, faq_vectors
    ).flatten()

    best_match_index = similarity_scores.argmax()
    best_score = similarity_scores[best_match_index]

    if best_score < 0.25:
        answer = "Sorry, I couldn't understand your question. Please try asking something related to programming or AI."
    else:
        answer = faqs[best_match_index]["answer"]

    return jsonify({
        "answer": answer,
        "similarity": round(float(best_score), 2)
    })


if __name__ == "__main__":
    app.run(debug=True)
