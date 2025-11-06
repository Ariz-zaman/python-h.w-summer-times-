month = input("Enter the month name: ").lower()

if month in ["june", "july", "august"]:
    print("It's summer time! 🌞")
elif month in ["march", "april", "may"]:
    print("It’s spring, summer’s close! 🌸")
elif month in ["september", "october", "november"]:
    print("It’s autumn! 🍂")
else:
    print("It’s winter time! ❄️")
