int_list = input().replace(' ', '').split(',')

new_list = []
higher_n = 0

for n in int_list:
    if int(n) % 2 == 0:
        new_list.append(int(n) ** 2)
        
new_list.sort(reverse=True)
print("entrada = ", int_list)
print("saída = ", new_list)