# 🎓 StudyPilot AI

An AI-powered study planner that predicts exam readiness, generates personalized study plans, and provides intelligent guidance through an AI Study Coach.

---

## 🚀 Features

- 📊 Predicts exam readiness using a Machine Learning model
- 📚 Generates a personalized study plan
- ⏰ Creates a daily study schedule
- 🤖 AI Study Coach powered by Google Gemini
- 📈 Tracks study readiness
- 🎨 Interactive Streamlit dashboard

---

## 🖥️ Tech Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Google Gemini API
- Joblib

---

## 📂 Project Structure

```
StudyPilot-AI/
│
├── app.py
├── chatbot.py
├── planner.py
├── predict.py
├── progress.py
├── utils.py
├── train_model.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── models/
│
├── data/
│
└── .env
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/MonishPadala-13/StudyPilot-AI.git
```

Move into the project:

```bash
cd StudyPilot-AI
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## ▶️ Run the App

```bash
streamlit run app.py
```

---

## 📸 Screenshots

![home page](<img width="1917" height="1078" alt="Screenshot 2026-07-11 175131" src="https://github.com/user-attachments/assets/f7d0e545-fb70-44ea-a2c6-e288f82f204b" />


---

## 👨‍💻 Author

**Monish Padala**

Mechanical Engineering Student  
National Institute of Technology Patna

GitHub:
https://github.com/MonishPadala-13

---

## ⭐ Future Improvements

- PDF syllabus upload
- Progress history visualization
- Cloud database integration
- Mobile-friendly interface
- User authentication
