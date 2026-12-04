input = open('AdventOfCode/aoc-2026/Jente/input3.txt', 'r').read()
# if #, is there a # equadistant i right, below and below&right? foreach #, then foreach i away from that #.
# Need it to be a grid with readable x y coordinates to check locations easily. 
squares = 0
ys=input.splitlines()
# gridbased squares
for y in range(len(ys)):
    for x in range(len(ys[y])):
        if ys[y][x] == "#":
            i=1 # distance from original
            while x+i < len(ys[y]) and y+i < len(ys):  
                
                if ys[y][x+i] == "#" and ys[y+i][x]=="#"and ys[y+i][x+i]=="#": # check horizontal, vertical and diagonal match of gridbased squares
                    squares+=1
                j=1
                while x+i < len(ys[y]) and y+j+i < len(ys) and x-j >=0:  
                    if ys[y+j][x+i] == "#" and ys[y+i][x-j] == "#" and ys[y+j+i][x+i-j] == "#": # checks loop of rotated squares
                        squares+=1
                    j+=1
                i+=1
print(squares)

# Rotated squares, must still have the same corner, but x and y distance do not have to be the same
# also constantly swap x and y distance. Example from the 1 square online: Starting at the first y encountered # +2x+4y, -2x+6y, -4x+2y. 
# Loop with new x and y constantly: First +ix+jy, then from there +iy-jx, then from there -ix-jy. Another -iy+jx would get back home.
# OR, from base #: check at +ix+jy, at -jx+iy, at +i+jy+i-jx
# where i and j, x and y distance. 

