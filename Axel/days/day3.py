def main (inputfile):
    part1(inputfile)
    part2(inputfile)



def part2(inputfile):
    coords = parse_input(inputfile)
    total = 0
    for i in range(0,len(coords)-1):
        for j in range(0,len(coords)-1):
            for k in range(1,len(coords)-max(i,j)):
                for l in range(j,j+k):
                   if (l in coords[i] and
                        j+j-l+k in coords[i+k] and
                        k+j in coords[i+l-j] and
                        j in coords[i+j-l+k]):
                        total += 1

    print("part2:",total)
                    

def part1(inputfile):
    coords = parse_input(inputfile)
    total = 0
    for i,list in enumerate(coords):
        for j,position in enumerate(list):
            for next_position in list[j+1:]:
                if next_position != [] and len(coords) > next_position-position + i:
                    if position in coords[next_position-position+i] and next_position in coords[next_position-position+i]:
                        total += 1

    print("part1:",total)

def parse_input(inputfile) -> list:
    file = open(inputfile, "r")
    lines = file.read().splitlines()
    coords = []
    for line in lines:
        line_coords = []
        for j,kar in enumerate(line):
            if kar == '#':
                line_coords.append(j)
        coords.append(line_coords)
    return coords

