number=[18,47,29,98,29]
maximum=number[0]
minimum=number[1]
for i in number:
    if i>maximum:
        maximum=i
    if i<minimum:
        minimum=i
print(maximum)
print(minimum)

