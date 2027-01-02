

def days_to_units(num_of_days, conversion_unit):
    if conversion_unit.lower() == "hours":
        return f"{num_of_days} days are {num_of_days * 24} {conversion_unit}"
    elif conversion_unit.lower() == "minutes":
        return f"{num_of_days} days are {num_of_days * 24 * 60} {conversion_unit}"
    else:
        return "Unsupported unit!"

def validate_and_execute(days_and_init_dictionary):
    try:
        user_input_number = int(days_and_init_dictionary["days"])

        if user_input_number > 0:
            days_to_hours = days_to_units(
                user_input_number, days_and_init_dictionary["unit"]
            )
            print(days_to_hours)
        elif user_input_number == 0:
            print("You entered ZERO, please enter valid positive number next time!")
        else:
            print(
                "You entered negative number value, please enter valid positive number next time!"
            )
    except ValueError:
        print("Your input is not a valid number. STOP IT!!!!")


user_input_message = "Hey user, enter number of days and coversion unit (number of days:unit) \n"