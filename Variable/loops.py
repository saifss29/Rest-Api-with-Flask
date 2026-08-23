# number=7

# while True:
#     user_input=input("If you like to play?(Y/n) ")
#     if user_input=="n":
#         print("Thanks for playing!")
#         break
    
#         user_number==int(input("Guess the number:"))
#         if user_number==number:
#             print("You guessed it right!")
#         elif abs(number-user_number)==1:
#             print("You were off by one.")
#         else:
#             print("You guessed it wrong.")



friends=["Alice", "Bob", "Charlie", "David"]
starts_c=[friend for friend in friends if friend.startswith("C")]
starts_b=[friend for friend in friends if friend.startswith("B")]

print(starts_c)
print(starts_b)

