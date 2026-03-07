# 🎤 Voice Health Assistant (BMI Calculator)

## 📌 Overview

I developed this project as a simple Python-based Voice Health Assistant that calculates a user's Body Mass Index (BMI) and provides health recommendations. The program interacts with the user using voice input and voice output, making it more interactive than a normal BMI calculator.

In this project, the user provides information such as name, age, height, and weight through voice commands. The system then calculates the BMI, determines the health category, and gives health advice, diet suggestions, and workout recommendations.

This project helped me learn how to combine voice technologies with Python programming to build a simple health chatbot.

---

## 🚀 Features

* Voice-based interaction with the user
* BMI calculation using height and weight
* BMI category detection (Underweight, Normal Weight, Overweight, Obesity)
* Personalized health advice
* Diet recommendations
* Workout suggestions
* Voice responses using text-to-speech

---

## 🧠 BMI Categories Used

| BMI Range      | Category      |
| -------------- | ------------- |
| Less than 18.5 | Underweight   |
| 18.5 – 24.9    | Normal Weight |
| 25 – 29.9      | Overweight    |
| 30 and above   | Obesity       |

---

## 🛠 Technologies I Used

* Python
* SpeechRecognition (for voice input)
* pyttsx3 (for text-to-speech)
* PyAudio

---

## 📦 Installation

First install the required libraries:

```bash
pip install SpeechRecognition pyttsx3 pyaudio
```

If PyAudio fails to install on Windows:

```bash
pip install pipwin
pipwin install pyaudio
```

---

## ▶️ How to Run the Project

1. Clone this repository

```bash
git clone https://github.com/YOUR_USERNAME/health-chatbot.git
```

2. Go to the project folder

```bash
cd health-chatbot
```

3. Run the program

```bash
python bmi_chatbot.py
```

---

## 💡 Example Interaction

User says:

* My name is Arun
* Age 21
* Height 1.7 meters
* Weight 70 kilograms

The assistant calculates BMI and responds with the health category and advice.

---

## 📈 Future Improvements

In the future, I would like to improve this project by adding:

* A graphical user interface
* Health history tracking
* Advanced AI health recommendations
* Web application version using Streamlit

---

## 👨‍💻 Author

This project was created by me as a beginner Python project to practice voice recognition, health analysis, and chatbot development.
