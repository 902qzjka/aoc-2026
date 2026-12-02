input = open('AdventOfCode/input1.txt', 'r').read()
counter = {}
data = input.splitlines()
# print(data)
for number in data: 
    if number in counter:
        counter[number]+=1
    else: 
        counter[number] = 1
    #print(number, " ", counter[number])

most=max(counter.values())
least=min(counter.values())
wanted1=[]
wanted2=[]

for key, value in counter.items():
    if value==most or value==most-1:
        wanted1.append(key)
    if value==least or value==least+1:
        wanted2.append(key)
answer1= int(wanted1[0])*int(wanted1[1])*int(wanted1[2])
answer2=int(wanted2[0])*int(wanted2[1])*int(wanted2[2])
print("answer 1 (most common): ", answer1)
print("answer 2 (least common): ", answer2)

