from pathlib import Path

def day1 ():
    count = [0]*1000
    with open("inputfiles/day1", "r") as file:
        for line in file:
            count[int(line)] += 1
    sorted_arr = sorted(enumerate(count),key = lambda x: x[1])
    total = 1
    for i in sorted_arr[-3:]:
        total = total * i[0]

    print(total)

if __name__ == "__main__":
    day1()
