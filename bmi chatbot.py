

def cal_bmi(height,weight):
    bmi=weight/height**2
    return round(bmi,2)

def category(bmi):
    if bmi<18.5:
        return("underweight")
    elif bmi >18.5 and  bmi<25:
        return("normal weight")
    elif bmi< 30:
        return("Over weight")
    else:
        return("obesity")
    
def bmi_advice(bmi):
    if bmi < 18.5:
        return "Increase calorie intake and focus on strength training."
    elif bmi < 25:
        return "Maintain balanced diet and regular exercise."
    else:
        return "Reduce calorie intake and increase cardio workouts."

print("===== Welcome to Basic Health Bot =====")





name=input("enter your name:")
age=input("enter your age:")
height=float(input("enter your height in M:"))
weight=float(input("enter your weight in KG:"))
print(f"\nHello {name}! Let's check your health status.")


if height <=0 or weight <=0:
    print("Enter a valid value for height and weight")
    exit()



bmi=cal_bmi(height,weight)
cat=category(bmi)
adv=bmi_advice(bmi)

print("\n===== Health Report =====")
print("Name:",name)
print("age:",age)
print ("your bmi is :",bmi)
print("your category is:",cat)
print(adv)


