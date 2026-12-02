BASE = "roygbv"

def day2 ():
    file = open("inputfiles/day2", "r")
    program = file.read()

    print("part1:",calc_dist(program))

    program = sorted(
        program,
        key = lambda x: len(BASE)+1 if BASE.index(x)== 0 else BASE.index(x),
        reverse=True
    )

    print("part2:",calc_dist(program))
    

def calc_dist (program) -> int :
    dist = 0
    for kar in program:
        dist +=1
        while kar != BASE[dist % 6]:
            dist += 1
    return dist

if __name__ == "__main__":
    day2()