user_input = input().replace(" ", "")

if "+" in user_input:
    user_input_split = user_input.split("+")
    print(int(user_input_split[0]) + int(user_input_split[1]))
elif "-" in user_input:
    user_input_split = user_input.split("-")
    print(int(user_input_split[0]) - int(user_input_split[1]))
elif "*" in user_input:
    user_input_split = user_input.split("*")
    print(int(user_input_split[0]) * int(user_input_split[1]))
elif "/" in user_input:
    user_input_split = user_input.split("/")
    print(float(user_input_split[0]) / float(user_input_split[1]))