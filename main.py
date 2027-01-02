from helper import user_input_message, validate_and_execute

user_input = ""

while user_input != "exit":
    user_input = input(user_input_message)

    days_and_unit = [element.strip() for element in user_input.split(":")]
    print(days_and_unit)
    days_and_init_dictionary = {"days": days_and_unit[0], "unit": days_and_unit[1]}
    print(days_and_init_dictionary)
    validate_and_execute(days_and_init_dictionary)
