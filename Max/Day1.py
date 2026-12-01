file = open("Day1.1data.txt")
data = file.read().splitlines()

stats = {}
for i in data:
    if i in stats:
        stats[i] += 1
    else:
        stats[i] = 1


top3 = sorted(stats.keys(), key=lambda stats: stats[1], reverse=True)[0:3]
bottom3 = sorted(stats.keys(), key=lambda stats: stats[1], reverse=False)[0:3]

print(top3)
print("Solution1=", int(top3[0])*int(top3[1])*int(top3[2]))
print(bottom3)
print("Solution2=", int(bottom3[0])*int(bottom3[1])*int(bottom3[2]))

"""
this is how I did it before, and its stupid
solutions1=[]
solutions2=[]
for i in [0,1,2]:
	solutions1.append(int(top3[i]))
	solutions2.append(int((bottom3[i])))

print(solutions1)
print("Solution1=", solutions1[0]*solutions1[1]*solutions1[2])

print(solutions2)
print("Solution2=", solutions2[0]*solutions2[1]*solutions2[2])

key1 = 43117448 #i just wrote the output here already
key2 = 9623400
"""
