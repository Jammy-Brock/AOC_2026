### This is probably massivley overcomplicated as I tried to rpredict part 2 at the same time -
## Either way was good to run and debug recursiveness WITHOUT AI
##Improvments - could itterate more efficiently - not do a hard search filter it a bit when itterating


import os
import copy

part1 = False


file = r"Input_Files\Day_3.txt"

cwd = os.getcwd()
path = os.path.join(cwd,file)


dict_of_values={}

def x_checker(positions_dict,current_coord):
    for coords in positions_dict:
        current_square = [current_coord]
        if coords == current_coord:
            continue
        elif coords[0] >= current_coord[0] and current_coord[1]<coords[1]:#Instead of hard locking at a level just making sure it is going lower or more left then current selection
            
            x_diff = coords[0] - current_coord[0]
            y_diff = coords[1] - current_coord[1]

            diff = [y_diff,x_diff]


            current_square.append(coords)

            y_checker(positions_dict,current_square,current_coord,diff)##cehcks if viable y
            
    current_square = [current_coord]
        
    return 




def y_checker(positions_dict,current_square,current,diff):
    
    for coords in positions_dict:
        #print(current_square,current,coords,"This:",diff[0],"Match:",(coords[0]-current[0]),"This:",diff[1],"Match:",(coords[1]-current[1]))
        if coords in current_square:
            #print(current_square,coords,"Fail")
            continue
        
        
        elif (coords[0]-current[0])==diff[0] and (coords[1]-current[1])==-diff[1]:#IS the checked item have the same x position and greater y position y had wrong sign
            ##print(current_square,coords)
            if len(current_square) != 3:#is this our first corner in the new square
                if coords[0]-current[0]!= current_square[1][1]-current_square[0][1]:
                    continue
                else:       
                    current_square.append(coords)             #if it is add to square
                    #print(current_square)
                    iftrue = y_checker(positions_dict,current_square,current_square[1],diff)#re call with new value for current
                    if iftrue == True:#if it has returned a true value e.g the itteration is complete pop 3rd value as to allow more searches to take place with first two values
                        current_square.pop(-1) 
            else:#If we have 3 values 
                #print(current_square,coords,"diff:",diff,"Equation:",coords[0]-current[0],"Equation 2:",coords[1]-current[1])
                if (coords[0]-current[0])==diff[0] and (coords[1]-current[1])==diff[1]:#does the have matching y coordinates to the 3rd value
                    current_square.append(coords)
                    dict_of_values[str(current_square)]=1#
                    continue
                else:#it has matching y coords
                    #print("gone")
                    current_square.append(coords)#add to square
                    dict_of_values[str(current_square)]=1#add to dict of complketed values
                    return True



grid = []

with open(path,"r") as f:
    for lines in f:
        grid.append(lines.strip())

positions_dict = {}

for i,line in enumerate(grid):
    for j,digit in enumerate(line):
        if digit == "#":
            positions_dict[i,j] = 1


for current_coord in positions_dict:
    x_checker(positions_dict,current_coord)

print(len(dict_of_values))