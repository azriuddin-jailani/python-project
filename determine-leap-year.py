# Check whether the year entered by the user is a leap year or not

try:
  year = int(input("Which year do you want to check? "))
except ValueError:
  print("Please enter a whole number, for example 2024")
else:
  if year % 4 != 0:
    print("Not leap year")
  elif year % 100 != 0:
    print("Leap year")
  elif year % 400 != 0:
    print("Not leap year")
  else:
    print("Leap year")
