# AI FAQ Chatbot

## Project Overview
The AI FAQ Chatbot is a web-based application developed using Python and Flask. It answers frequently asked questions using Natural Language Processing (NLP) techniques.

The chatbot uses TF-IDF Vectorization and Cosine Similarity to identify the most relevant answer based on the user's question.

## Features
- Interactive chatbot interface
- Automatic FAQ matching
- NLP-based question processing
- TF-IDF Vectorization
- Cosine Similarity
- Instant responses
- Fallback response for unknown questions

## Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- Scikit-learn

## Project Structure

```text
CodeAlpha_FAQ_Chatbot/
│
├── app.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd CodeAlpha_FAQ_Chatbot
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment (Windows):

```bash
venv\Scripts\activate
```

5. Install the required packages:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python app.py
```

7. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## How It Works

1. The user enters a question in the chatbot.
2. The system processes the question using TF-IDF.
3. Cosine Similarity compares it with stored FAQ questions.
4. The chatbot selects the most relevant answer.
5. If no suitable match is found, it displays a fallback message.

## Internship Project

**Program:** CodeAlpha AI Internship  
**Task:** FAQ Chatbot  
**Developer:** Yazhshree B

