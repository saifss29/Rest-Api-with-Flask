# users = [
#     (1, "Saif", "1234"),
#     (2, "John", "5678"),
#     (3, "Alex", "abcd")
# ]

# user_mapping={user[1]:user for user in users}

# username_input=input("Enter your name : ")
# password_input=input("Enter your password : ")

# _,username,password=user_mapping[username_input]

# if password_input==password:
#     print("Your info are corect!")
# else:
#     print("Your info are incorrect!")


from typing import List
def list_average(sequence: List) -> float:
    return sum(sequence)/len(sequence)
print(list_average(1))



