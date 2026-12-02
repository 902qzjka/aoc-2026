input = open('AdventOfCode/aoc-2026/Jente/input2.txt', 'r').read()
order = ["r", "o", "y", "g", "b", "v"]

# For each instruction there is movement. Constantly look at the supposed distance between current and next, travel that.
# The waypoints repeat endlessly in the pattern. The program says where it needs to go. The TRACK is in order, the movement program is not! 
# Must go through whole program, so each in that is at least 1 step. 

distance =0
current="r"
for next in input:
    if next == current:
        move=6
    elif order.index(next) > order.index(current):
        move = order.index(next) - order.index(current)   
    else: 
        move= (order.index(next) - order.index(current))+6
    distance+=move
    #print(current, move, next)
    current=next
print("Program distance: ", distance)

# 2.2
# Longest route
# Count each, 6 for most distance between steps, 5 for changing color. So shouldn't it just be len(input)*6-5 (for switches) 
# Er zijn geen bs! Dus beste orde is r >5> v >5> g >4> y>5 >o, is nog steeds -5 (1 minder switch, maar 1 groter) 
print("Longest distance: ", len(input)*6-5)