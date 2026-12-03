def main (inputfile):
    file = open(inputfile, "r")
    lines = file.read().splitlines()
    coords = []
    for line in lines:
        line_coords = []
        for j,kar in enumerate(line):
            if kar == '#':
                line_coords.append(j)
        coords.append(line_coords)

    total = 0
    for i,list in enumerate(coords):
        for j,position in enumerate(list):
            for next_position in list[j+1:]:
                if next_position != [] and len(coords) > next_position-position + i:
                    if position in coords[next_position-position+i] and next_position in coords[next_position-position+i]:
                        total += 1

    print(total)




