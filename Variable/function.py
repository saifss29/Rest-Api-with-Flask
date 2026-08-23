# def user_age_in_seconds():
#     user_age=int(input("Enter your age : "))
#     age_seconds=user_age*365*24*60*60
#     print(f"Your age in seconds is : {age_seconds} seconds.")

# print("Welcome to the age in seconds calculator!")
# user_age_in_seconds()
# print("Thank you for using the calculator!")


# def user_age_in_seconds():
#     user_age=int(input("Enter your age : "))
#     age_seconds=user_age*365*24*60*60
#     print(f"Your age in seconds is : {age_seconds} seconds.")

# print("Welcome to the age Calculator!")
# user_age_in_seconds()
# print("GoodBye!")



# def add(x,y):
#     print(x+y)
#     return x+y
# result = add(5,6)
# print(result)


def divide(divider,divisor):
    if divisor!=0:
        return divider/divisor
    else:
        return "You fool!"

result = divide(10,2)*5
print(result)