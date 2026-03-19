print('=== Roller Coaster Requirement ===')
height = int(input("What is your height in cm?: "))
credits = int(input("How many credits do you have?: "))

min_height = 150
min_credits = 50

if height >= min_height and min_credits >= 50:
  print('Enjoy the ride!')

elif credits >= min_credits:
  print('You are not tall enough to ride.')

elif height >= min_height:
  print("You don't have enough credits.")

else:
  print("You have not met either requirement.")