import os
import copy

part1 = False


file = r"Input_Files\Day_2.txt"

cwd = os.getcwd()
path = os.path.join(cwd,file)

letters = []

with open(path,"r") as f:
    for lines in f: 
        letters.append(lines.strip())

letters = str(letters[0])

letter_order = "roygbv"

count = 1
distance_traveled = 0

if part1 == True:
    for letter in letters:
        #print(letter)
        if letter == letter_order[count]:
            #print(letter,letter_order[count],distance_traveled,"found")
            count+=1
            distance_traveled+=1
            if count == 6:
                count = 0
            continue
        else:
            while letter != letter_order[count]:
                #print(letter,letter_order[count],distance_traveled)
                count+=1
                distance_traveled+=1
                if count == 6:
                    count = 0

            count+=1
            distance_traveled+=1
            if count == 6:
                count = 0
            #print(letter,letter_order[count],distance_traveled,"found")
    print(distance_traveled)        
else:
    letter_count = {}
    for letter in letters:
        if letter not in letter_count:
            letter_count[letter] = 1
        else:
            letter_count[letter]+=1

    distance_traveled+= 6*letter_count["r"]
    print(6*letter_count["r"],distance_traveled)
    
    
    
    
    distance_traveled+= 5+((6*letter_count["o"]-1))
    print(5+(6*(letter_count["o"]-1)))
    distance_traveled+= 5+((6*letter_count["y"]-1))
    print(5+(6*(letter_count["y"]-1)))
    distance_traveled+= 5+((6*letter_count["g"]-1))
    print(5+(6*(letter_count["g"]-1)))
    distance_traveled+= 5+((6*letter_count["b"]-1))
    print(5+(6*(letter_count["b"]-1)))
    distance_traveled+= 5+((6*letter_count["v"]-1))
    print(5+(6*(letter_count["v"]-1)))
    print(distance_traveled)

