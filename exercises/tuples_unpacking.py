user_input = ""
list = []
while True:
    user_input = input().replace(" ", "")
    if "sair" in user_input.lower():
        break
    user_input_split = user_input.split(",")
    infos = tuple(user_input_split)
    if int(infos[1]) >= 18:
        list.append(infos)

list.sort(key=lambda idx: idx[0])
print(list)