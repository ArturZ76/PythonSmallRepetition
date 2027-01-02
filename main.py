calculation_to_units = 24
name_of_units = "hours"
user_input = ""

# print("20 days are "+ str(minutes) + " minutes")

def days_to_units(num_of_days):
    return (
        f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_units}"
    )

def validate_and_execute():
    try:
        user_input_number = int(number_of_days_element)
        if user_input_number > 0:
            days_to_hours = days_to_units(user_input_number)
            print(days_to_hours)
        elif user_input_number == 0:
            print("You entered ZERO, please enter valid positive number next time!")
        else:
            print(
                "You entered negative number value, please enter valid positive number next time!"
            )
    except ValueError:
        print("Your input is not a valid number. STOP IT!!!!")


while user_input != "exit":
    user_input = input(
        "Hey user, enter number of days as a coma separated list and I will convert it to hours! \n"
    )
    for number_of_days_element in user_input.split(","):
        validate_and_execute()
