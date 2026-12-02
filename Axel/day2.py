BASE = "roygbv"

def day2 ():
    file = open("inputfiles/day2", "r")
    program = file.read()
    total = 0
    for kar in program:
        total +=1
        while kar != BASE[total % 6]:
            total += 1
    print(total)


if __name__ == "__main__":
    day2()