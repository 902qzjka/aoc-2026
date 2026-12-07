def main (inputfile):
    part1(inputfile)
    #part2(inputfile)

def part1(inputfile):
    file = open(inputfile, "r")
    connections = file.read().splitlines()
    lights = {}
    #set up the connecting lights and make them bi-directional
    for connection in connections:
        splitline = connection.split('-')
        ends = splitline[1].split(',')
        for end in ends:
            if end in lights:
                lights[end] = lights[end]+[splitline[0]]
            else: 
                lights[end] = [splitline[0]]
        if splitline[0] in lights:
            lights[splitline[0]] = lights[splitline[0]]+ends
        else:
            lights[splitline[0]] = ends

    min = 99999
    min_light = []

    #for every light find the longest path to any node
    for light in lights:
        steps = 0
        checked = []
        next_lights = [light]
        while(True):
            temp = []
            steps += 1
            if next_lights == []:
                break
            for start in next_lights:
                for outer_lights in lights[start]:
                    if outer_lights != start and not outer_lights in checked and not outer_lights in temp:
                        temp = temp+[outer_lights]
                checked = checked+[start]
            next_lights = temp

        #keep track of the shortest longest path
        if steps < min:
            min = steps
            min_light = light
    print(min_light)
        

