height=float(input("enter your height "))
weight=float(input("enter your weight"))
BMI=weight/height**2
print("your BMI is :",BMI)

if BMI<=19 :
    print("you are underweight")
elif BMI<=25 :
    print("you are HEALTHY")
elif BMI<=30 :
    print("you are overweight")
elif BMI<=35 :
    print("you are serverly overweight")
elif BMI<=40 :
    print("you are obese")
else :
    print("extremely obese")