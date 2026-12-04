


import os
import copy

part1 = False


def checker(line,test_sample,length,left_over):

    test_compaison = (test_sample*length)+line[:left_over]

    for index,item in enumerate(test_compaison):
        
        if item == line[index]:
            continue
        elif item == "?" or line[index] == "?":
            continue
        else:
            return False


    all_questions = True
    for items in test_sample:
        if items != "?":
            all_questions = False
    if all_questions:    
        return False
    #print(line,test_compaison,test_sample)
    return True





file = r"Input_Files\Day_4.txt"

cwd = os.getcwd()
path = os.path.join(cwd,file)


grid = []

with open(path,"r") as f:
    for lines in f:
        grid.append(lines.strip())


current_version_dict = {}

for line in grid:
    for i in range(len(line)):

        test_sample = line[0:i]

        if len(test_sample) == 0:
            continue

        else:
            test_sample = line[0:i]

            #print(len(line),len(test_sample),line)
            length = len(line)//len(test_sample)
            left_over = len(line)%len(test_sample)

            

            if checker(line,test_sample,length,left_over) == True:

                print("Finished Sample:",test_sample)
                break  