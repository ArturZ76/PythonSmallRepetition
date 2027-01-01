calculation_to_units = 24
name_of_units = "hours"

# print("20 days are "+ str(minutes) + " minutes")


def days_to_units(num_of_days):
    return f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_units}"

    
def validate_and_execute():
    if user_input.isdigit():
        user_input_number = int(user_input)
        if user_input_number > 0:
            days_to_hours = days_to_units(user_input_number)
            print(days_to_hours)
        elif user_input_number == 0:
            print( "You entered ZERO, please enter valid positive number next time!")
    else:
        print("Your input is not a valid number. STOP IT!!!!")


user_input = input("Hey user, enter a number of days and I will convert it to hours! \n-")

validate_and_execute()





