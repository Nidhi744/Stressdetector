# Student Stress Detector
sleep = int(input("Enter sleeping hours: "))
if sleep < 5:
    print("High Stress")
elif sleep < 7:
    print("Medium Stress")
else:
    print("Low Stress")
