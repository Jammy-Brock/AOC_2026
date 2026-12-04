


import os
import copy

part1 = False

letters = ["r","o","y","g","b","v"]

def combinations_generator(barcode,list_of_combo):
    if "?" not in barcode:
        list_of_combo.append(barcode)
        return list_of_combo
    
    for letter in letters:
        new_barcode = barcode.replace("?", letter, 1)
        combinations_generator(new_barcode,list_of_combo)
    return list_of_combo


def checker(line,test_sample,length,left_over):

    test_compaison = (test_sample*length)+test_sample[:left_over]

    for index,item in enumerate(test_compaison):
        if item == line[index] or line[index] == "?":###GOT AI to add the or statement as did everything else and too late in the day
            continue
        else:
            return False
    return True


def logic(line):
    
    for i in range(len(line)):
        #print("f",i,line)
        test_sample = line[0:i+1]

        if len(test_sample) == 0:
            continue
        else:
            test_sample = line[0:i+1]

            length = len(line)//len(test_sample)
            left_over = len(line)%len(test_sample)
            list_of_samples = combinations_generator(test_sample,[])
            #print(list_of_samples)
            #print(list_of_samples)
            #print(list_of_samples,test_sample)
            for items in list_of_samples:
                #print(line,items,length,left_over)
                if checker(line,items,length,left_over) == True:
                    #print("Finished Sample:",test_sample)
                    return len(test_sample)


file = r"Input_Files\Day_4.txt"

cwd = os.getcwd()
path = os.path.join(cwd,file)


grid = []

with open(path,"r") as f:
    for lines in f:
        grid.append(lines.strip())

vals = []

for line in grid:
    vals.append(logic(line))
print(sum(vals))