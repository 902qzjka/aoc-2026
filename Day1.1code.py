file = open("Day1.1data.txt")
data = file.read().splitlines()

stats = {}
for i in data:
    if i in stats:
        stats[i] += 1
    else:
        stats[i] = 1


top3 = sorted(stats.items(), key=lambda stats: stats[1], reverse=True)[0:3]
bottom3 = sorted(stats.items(), key=lambda stats: stats[1], reverse=False)[0:3]

#how do I make this part better? I couldnt figure out how to work with the indices and is this the best way to make the empty list?
solutions1=[]
solutions2=[]
for i in [0,1,2]:
	solutions1.append(int(top3[i][0]))
	solutions2.append(int((bottom3[i][0])))

print(solutions1)
print("Solution1=", solutions1[0]*solutions1[1]*solutions1[2])

print(solutions2)
print("Solution2=", solutions2[0]*solutions2[1]*solutions2[2])

key1 = 43117448 #i just wrote the output here already
key2 = 9623400