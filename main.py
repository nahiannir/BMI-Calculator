print("=" * 40)
print("        ADVANCED BMI CALCULATOR")
print("=" * 40)

# Choose measurement system
print("\nChoose measurement system:")
print("1. Metric (kg, meters)")
print("2. Imperial (pounds, feet, inches)")

choice = input("\nEnter choice (1 or 2): ")

#  METRIC SYSTEM 
if choice == "1":
    weight = float(input("\nEnter weight in kilograms (kg): "))
    height = float(input("Enter height in meters (m): "))

    bmi = weight / (height ** 2)

#  IMPERIAL SYSTEM 
elif choice == "2":
    weight = float(input("\nEnter weight in pounds (lbs): "))

    feet = float(input("Enter height (feet): "))
    inches = float(input("Enter remaining inches: "))

    # Convert height to total inches
    total_inches = (feet * 12) + inches

    # BMI Formula for imperial units
    bmi = (weight / (total_inches ** 2)) * 703

#  INVALID INPUT 
else:
    print("\nInvalid choice. Please restart the program.")
    exit()

#  RESULTS 
print("\n" + "=" * 40)
print(f"Your BMI is: {bmi:.2f}")

# BMI Categories + Health Tips
if bmi < 18.5:
    print("Category: Underweight")
    print("Health Tip: Try eating nutrient-rich foods and maintaining a balanced diet.")

elif bmi < 25:
    print("Category: Normal Weight")
    print("Health Tip: Great job! Maintain your healthy lifestyle with exercise and good nutrition.")

elif bmi < 30:
    print("Category: Overweight")
    print("Health Tip: Regular exercise and healthier eating habits may help improve your BMI.")

else:
    print("Category: Obese")
    print("Health Tip: Consider consulting a healthcare professional for guidance on improving your health.")

print("=" * 40)
print("Thank you for using the BMI Calculator!")