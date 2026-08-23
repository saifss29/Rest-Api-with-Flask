# movies_watched={"The Matrix", "The Godfather", "Goodfellas"}
# user_input=input("Enter a movie you have watched: ")
# if user_input in movies_watched:
#     print(f"You have watched {user_input}.")
# else:
#     print(f"You have not watched {user_input}.")


number=7
user_input=input("Enter 'y' if you want to play: ").lower()

if user_input=="y":
    user_number=int(input("Guess the number:"))
    if user_number == number:
        print("You guessed it right!")
    elif abs(number - user_number)==1:
        print("You were off by one.")
    else:
        print("You guessed it wrong.")