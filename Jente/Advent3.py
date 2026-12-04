input = open('AdventOfCode/aoc-2026/Jente/input3.txt', 'r').read()
# if #, is there a # equadistant i right, below and below&right? foreach #, then foreach i away from that #.
# Need it to be a grid with readable x y coordinates to check locations easily. 
squares = 0
ys=input.splitlines()
for y in range(len(ys)):
    for x in range(len(ys[y])):
        if ys[y][x] == "#":
            i=1
            while x+i < len(ys[y]) and y+i < len(ys):  
                if ys[y][x+i] == "#" and ys[y+i][x]=="#"and ys[y+i][x+i]=="#": # check horizontal, vertical and diagonal match
                    squares+=1
                i+=1
print(squares)

# Rotated squares
