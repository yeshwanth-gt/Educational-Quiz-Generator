import streamlit as st
import pdfplumber
import docx
import nltk
import random
import spacy

# Download NLTK resources
nltk.download('punkt')
nltk.download('stopwords')

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Extract text from PDF
def extract_pdf_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text() + "\n"
    return text

# Extract text from DOCX
def extract_docx_text(file):
    doc = docx.Document(file)
    return "\n".join([para.text for para in doc.paragraphs])

# Generate quiz questions
def generate_quiz(text, num_questions=5, difficulty="Easy"):
    doc = nlp(text)
    sentences = [sent.text for sent in doc.sents if len(sent.text.split()) > 5]
    questions = []

    for i in range(min(num_questions, len(sentences))):
        sentence = sentences[i]
        words = [token.text for token in nlp(sentence) if token.is_alpha]

        if not words:
            continue

        # Pick a keyword (noun or verb)
        keywords = [token.text for token in nlp(sentence) if token.pos_ in ["NOUN", "VERB"]]
        if not keywords:
            continue

        correct = random.choice(keywords)

        # Difficulty levels
        if difficulty == "Easy":
            distractors = random.sample(words, min(3, len(words)))
        elif difficulty == "Medium":
            distractors = [w for w in words if w != correct][:3]
        else:  # Hard
            distractors = random.sample([w for w in words if w != correct], min(3, len(words)))

        options = list(set([correct] + distractors))
        random.shuffle(options)

        questions.append({
            "question": f"In the sentence: '{sentence}', which word is most important?",
            "options": options,
            "answer": correct
        })

    return questions

# Streamlit UI
st.title("📚 Educational Quiz Generator")
st.write("Upload study material and practice with auto-generated quizzes!")

uploaded_file = st.file_uploader("Upload a PDF, DOCX, or TXT file", type=["pdf", "docx", "txt"])
difficulty = st.selectbox("Select Difficulty Level", ["Easy", "Medium", "Hard"])
num_questions = st.slider("Number of Questions", 3, 10, 5)

if uploaded_file:
    if uploaded_file.type == "application/pdf":
        text = extract_pdf_text(uploaded_file)
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        text = extract_docx_text(uploaded_file)
    else:
        text = uploaded_file.read().decode("utf-8")

    st.subheader("Generated Quiz")
    quiz = generate_quiz(text, num_questions=num_questions, difficulty=difficulty)
    score = 0

    for idx, q in enumerate(quiz):
        choice = st.radio(q["question"], q["options"], key=f"q{idx}")
        if choice == q["answer"]:
            score += 1

    st.success(f"✅ Your Score: {score}/{len(quiz)}")