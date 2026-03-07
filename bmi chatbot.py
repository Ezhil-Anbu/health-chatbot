import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()

def speak(text):
    print(text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print("You said:", text)
        return text
    except:
        speak("Sorry, I didn't understand. Please try again.")
        return ""

def cal_bmi(height, weight):
    bmi = weight / (height ** 2)
    return round(bmi, 2)

def category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obesity"

def bmi_advice(bmi):
    if bmi < 18.5:
        return "You should increase calorie intake and focus on strength training."
    elif bmi < 25:
        return "Maintain a balanced diet and regular exercise."
    elif bmi < 30:
        return "Try moderate exercise and reduce high calorie foods."
    else:
        return "It is recommended to reduce calorie intake and increase cardio workouts."

def diet_plan(bmi):
    if bmi < 18.5:
        return "Eat foods rich in protein such as eggs, milk, nuts, and healthy carbohydrates."
    elif bmi < 25:
        return "Maintain a balanced diet with vegetables, fruits, proteins, and whole grains."
    else:
        return "Avoid junk food and sugary drinks. Increase fiber and vegetables."

def workout_plan(bmi):
    if bmi < 18.5:
        return "Strength training and muscle building exercises are recommended."
    elif bmi < 25:
        return "30 minutes of exercise daily like jogging, cycling, or yoga."
    else:
        return "Focus on cardio exercises such as running, swimming, or brisk walking."

print("===== Welcome to Voice Health Assistant =====")
speak("Welcome to the voice health assistant")

speak("Please say your name")
name = listen()

speak("Please say your age")

try:
    age = int(listen())
except:
    speak("Invalid age input")
    exit()


speak("Please say your height in meters")
try:
    height = float(listen())
except:
    speak("Invalid height input")
    exit()

speak("Please say your weight in kilograms")
try:
    weight = float(listen())
except:
    speak("Invalid weight input")
    exit()

if height <= 0 or weight <= 0:
    speak("Height and weight must be positive values")
    exit()

print(f"\nHello {name}! Let's check your health status.")
speak(f"Hello {name}. Let's check your health status")

bmi = cal_bmi(height, weight)
cat = category(bmi)
adv = bmi_advice(bmi)
diet = diet_plan(bmi)
workout = workout_plan(bmi)

print("\n===== Health Report =====")
print("Name:", name)
print("Age:", age)
print("BMI:", bmi)
print("Category:", cat)

report = f"Your BMI is {bmi}. You are in {cat} category."
speak(report)

print("\nHealth Advice:", adv)
speak(adv)

print("\nDiet Recommendation:", diet)
speak(diet)

print("\nWorkout Recommendation:", workout)
speak(workout)



