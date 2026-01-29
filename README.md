# 📚 Educational Quiz Generator

An AI-powered web app that helps students practice smarter by generating multiple-choice quizzes from uploaded study material. Just upload a PDF, DOCX, or TXT file — and let the app create contextual questions based on key concepts using NLP.

---

## 🚀 Features

✅ Upload PDF, DOCX, or TXT files  
🧠 NLP-based keyword extraction using spaCy and NLTK  
🧩 Auto-generated multiple-choice questions  
🎯 Adjustable difficulty levels (Easy, Medium, Hard)  
📊 Score tracking with instant feedback  
🎨 Clean Streamlit UI with interactive quiz mode  

---

## 🖼️ Screenshots

| Feature            | Screenshot |
|--------------------|------------|
| App Homepage       | ![App Homepage](screenshots/app_homepage.png) |
| File Upload        | ![File Upload](screenshots/file_upload.png) |
| Quiz Generation    | ![Quiz Generation](screenshots/quiz_generation.png) |
| Difficulty Levels  | ![Difficulty](screenshots/difficulty.png) |
| Score Display      | ![Score](screenshots/score.png) |

---

## 🛠 Installation

```bash
git clone https://github.com/yeshwanth-gt/Educational-Quiz-Generator.git
cd Educational-Quiz-Generator
pip install -r requirements.txt
python -m spacy download en_core_web_sm
streamlit run app.py