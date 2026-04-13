import random

def play_again():

  lowest_num = 1
  largest_num = 100
  answers = random.randint(lowest_num, largest_num)
  attempts = 0
  max_attempts = 7

  print("***************************WELOCOME TO THE NUMBER GUESSING GAME*************************************")
  print(f"Choose a number between {lowest_num} and {largest_num}")
  print(f"You have only {max_attempts} attempts, Good Luck!\n")

  while attempts < max_attempts:
    guess = input(f"Attempts {attempts + 1}: Guess your number: ")

    if guess.isdigit():
      guess = int(guess)
      attempts += 1

      if guess < lowest_num or guess > largest_num:
        print("The number is out of range")
        print(f"Select a number between {lowest_num} - {largest_num}")

      elif guess > answers:
        print("Too High!Try Again.")
      elif guess < answers:
        print("Too Low!Try Again.")
      else:
        print("CORRECT!")
        print(f"The correct answer was {answers}")
        print(f"The number attemps taken {attempts}")
        return

    else:
      print("Invalid Guess")
      print(f"Select a number between {lowest_num} - {largest_num}")
  
  print("\n You have used all your attempts")
  print(f"The correct was {answers}")

while True:
  play_again()
  again = input("Do you want to play again(Y / N): ")
  if again.strip().lower() != "y":
    print("Thanks for Playing! Good Bye")
    break
