list1 = input().replace(' ', '').split(',')

list2 = input().replace(' ', '').split(',')

intersection = []

for n1 in list1:
    if n1 in list2 and n1 not in intersection:
        intersection.append(n1)

print(intersection)