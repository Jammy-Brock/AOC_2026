import os
import copy

part1 = False


file = r"Input_Files\Day_1.txt"

cwd = os.getcwd()
path = os.path.join(cwd,file)



input_numbers = []

with open(path,"r") as f:
    for lines in f: 
        input_numbers.append(lines.strip())

input_numbers_dict = {}




for item in input_numbers:
    if item not in input_numbers_dict:
        input_numbers_dict[item] = 1
    else:
        input_numbers_dict[item] += 1



first = [10000000,0]
second = [10000000,0]
third = [10000000,0]

if part1 == True:

    for numbers in input_numbers_dict:
        print(input_numbers_dict[numbers])
        if input_numbers_dict[numbers] > first[0]:
            third = second
            second = first 
            first = [input_numbers_dict[numbers],numbers]
        elif input_numbers_dict[numbers] > second[0]:
            third = second
            second = [input_numbers_dict[numbers],numbers]
        elif input_numbers_dict[numbers] > third[0]:
            third = [input_numbers_dict[numbers],numbers]

    print(first,second,third)
    print(int(first[1])*int(second[1])*int(third[1]))

else:
    for numbers in input_numbers_dict:
        print(input_numbers_dict[numbers])
        if input_numbers_dict[numbers] < first[0]:
            third = second
            second = first 
            first = [input_numbers_dict[numbers],numbers]
        elif input_numbers_dict[numbers] < second[0]:
            third = second
            second = [input_numbers_dict[numbers],numbers]
        elif input_numbers_dict[numbers] < third[0]:
            third = [input_numbers_dict[numbers],numbers]

    print(first,second,third)
    print(int(first[1])*int(second[1])*int(third[1]))