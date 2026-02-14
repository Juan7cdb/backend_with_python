import random


def choose_option():
  options = ("rock", "paper", "scissors")
  user_option = input("""
  Please, choose one option:
  Rock.
  Paper.
  Scissors.

  Which option do yo choose? => 
  """)
  user_option = user_option.lower()
  
  if not user_option in options:# Cuando la opcion no es validoa
    print("Invalidate option!")
    return None, None # Importante para hacer el cotinue
  
  computer_option = random.choice(options)
  print("Your option are: ", user_option)
  print("Computer option is: ", computer_option)
  return user_option, computer_option


def check_rules(user_option, computer_option, user, computer):
  if user_option == computer_option:
    print(f"Escojo {computer_option}")
    print("Empatamos!")
    
  
  elif user_option == "rock" and computer_option == "paper":
    print(f"Escojo {computer_option}")
    print("Haz perdido, juguemos de nuevo")
    user = user
    computer += 1
  
  elif user_option == "paper" and computer_option == "scissors":
    print(f"Escojo {computer_option}")
    print("Haz perdido, juguemos de nuevo")
    user = user
    computer += 1
  
  elif user_option == "scissors" and computer_option == "rock":
    print(f"Escojo {computer_option}")
    print("Haz perdido, juguemos de nuevo")
    user = user
    computer += 1
  
  elif user_option == "scissors" and computer_option == "paper":
    print(f"Escojo {computer_option}")
    print("Haz ganado, creo que hiciste trampa!")
    user += 1
    computer = computer
  
  elif user_option == "paper" and computer_option == "rock":
    print(f"Escojo {computer_option}")
    print("Haz ganado, creo que hiciste trampa!")
    user += 1
    computer = computer
  
  elif user_option == "rock" and computer_option == "scissors":
    print(f"Escojo {computer_option}")
    print("Haz ganado, creo que hiciste trampa!")
    user += 1
    computer = computer
  
  else:
    print("Estamos jugando Rock, Paper, Scissors!")

  return user, computer


def run_game():
  round = 1
  user = 0
  computer = 0
  
  while True:
    print("*" * 10)
    print("ROUND", round)
    print("*" * 10)

    user_option, computer_option = choose_option()
    user, computer = check_rules(user_option, computer_option, user, computer)

    if user > 5:
      print("Haz ganado :(")
      break
      
    elif computer > 5:
      print("HE ganadooo YUJU")
      break


run_game()