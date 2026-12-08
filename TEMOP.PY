while True:
  answer = input("What is the capital of France? ").strip().lower()

  if answer == "paris":
    print("The answer is correct!")
    break
  else:
    print("The answer is wrong. Try again!")

# Asks user to enter
while True:
    user_input = input("What is the capital of France? ").lower()
    if user_input == "paris":
        print("The answer is correct")
        break
    else:
        print("The answer is incorrect")