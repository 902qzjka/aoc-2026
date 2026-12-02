def main (inputfile):
    count = [0]*1000
    with open(inputfile, "r") as file:
        for line in file:
            count[int(line)] += 1
            
    sorted_arr = sorted(enumerate(count),key = lambda x: x[1])
    total = 1
    for i in sorted_arr[-3:]:
        total = total * i[0]

    print("answer part 1:",total)
    total = 1

    sorted_arr = list(filter(lambda x: x[1] != 0, sorted_arr))

    for i in sorted_arr[:3]:
        total = total * i[0]

    print("answer part 2:",total)

