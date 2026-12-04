


import os
import copy

part1 = False

def minimum_charicter_string(barcode):

    letters = ["r","o","y","g","b","v"]

    check_string = ""

    for letter in barcode:
        check_string+=letter
        sucsess, sucsess_snippet = parse_through_barcode(barcode,check_string)
        if sucsess:
            return sucsess_snippet


def parse_through_barcode(barcode,current_snippet):

    len_of_check = len(current_snippet)
    offset = 0
    last_check = False

    for i in range(len(barcode)):


        if ((len_of_check*i)+len_of_check-offset)==len(barcode):
            last_check = True

        if ((len_of_check*i)+len_of_check-offset)>len(barcode):
            while ((len_of_check*i)+len_of_check-offset)>len_of_check:
                offset+=1
            last_check = True

        
        else:


            #print(barcode[(len_of_check*i):((len_of_check*i)+len_of_check-offset)],current_snippet[:len_of_check-offset])
            #print((len_of_check*i)+len_of_check-offset,len(barcode))
            if barcode[(len_of_check*i):((len_of_check*i)+len_of_check-offset)] == current_snippet[:len_of_check-offset]:
                if last_check == True:
                    return True,current_snippet
                
            else:
                return False,""
    return False,""



def check_combinations(barcode,list_of_combo):
    if "?" not in barcode:
        list_of_combo.append(barcode)
        return list_of_combo
    
    for letter in letters:
        new_barcode = barcode.replace("?", letter, 1)
        check_combinations(new_barcode,list_of_combo)

        
letters = ["r","o","y","g","b","v"]


file = r"Input_Files\Day_4.txt"

cwd = os.getcwd()
path = os.path.join(cwd,file)

grid = []

with open(path,"r") as f:
    for lines in f:
        grid.append(lines.strip())

max_number = []

for barcode in grid:
    if "?" in barcode:
        print(len(list_of_combo))
        list_of_combo = check_combinations(barcode,list_of_combo)
        for attempt in list_of_combo:
            if len(minimum_charicter_string(barcode)) == 1:
                print(1)
                
            max_number.append(len(minimum_charicter_string(barcode)))

        print(max(max_number))
    else:
        print(minimum_charicter_string(barcode))