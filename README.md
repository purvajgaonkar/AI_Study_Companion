# AI Study Companion

A small prototype of an AI-powered study assistant that helps students understand concepts and test their knowledge through quick quizzes. The goal of this project is to explore how generative AI can make learning more interactive and engaging for students.

The application allows a student to enter a topic, receive a simple explanation, generate practice questions, and track learning progress through a basic gamification system.

This project was built as part of the **AI Engineering Internship Round 1 assignment at S3K Technologies (MYAIGURU)**.

---

## Features

### Concept Explanation
Students can enter any topic and the AI tutor explains it in simple and easy-to-understand language.

### Quiz Generation
The system can automatically generate short multiple-choice quizzes based on the selected topic.

### Gamified Progress
To keep students motivated, the app tracks learning progress using:
- Experience points (XP)
- Learning levels
- Progress tracking

Students earn XP whenever they learn new concepts or complete activities.

### Student Dashboard
The sidebar displays:
- Current learning level
- Total XP earned
- Progress toward the next level

---

## Tech Stack

This project was built using:
- Python  
- Streamlit (for the web interface)  
- Groq API  
- Llama 3 (for AI-generated explanations and quizzes)

---

## How It Works

1. The student enters a topic they want to study.
2. The application sends the request to the AI model through the Groq API.
3. The model generates either an explanation or quiz questions.
4. The result is displayed in the interface.
5. The system updates the student's XP and progress.

---

## Project Structure

AI_Study_Companion
│
├── app.py
├── requirements.txt
└── README.md


---

## Running the Project

Install the required packages:
pip install -r requirements.txt

Run the application:
streamlit run app.py

The app will open automatically in your browser.

---

## Example Use Case

A student preparing for an exam could:
1. Enter a topic such as **Binary Trees**
2. Read the AI explanation
3. Generate quiz questions to test understanding
4. Earn XP while learning

---

## Future Improvements

Possible improvements for the project:
- Automatic quiz answer checking
- Saving student learning history
- Topic recommendations
- Leaderboard for multiple students
- Improved UI styling

---

## Author

**Purvaj Gaonkar**  
B.Tech Computer Engineering  
Vidyalankar Institute of Technology, Mumbai