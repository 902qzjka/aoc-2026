f = open("Day2.1data.txt")
file = f.read().splitlines()

data=list(file[0])

for i in range(len(data)):
	#iets wat r-o-y-g-b-v in 1-2-3-4-5-6 omzet
	a=data[i]
	if a == 'r':
		data[i]=1
	elif a == 'o':
		data[i]=2
	elif a == 'y':
		data[i]=3
	elif a == 'g':
		data[i]=4
	elif a == 'b':
		data[i]=5
	elif a == 'v':
		data[i]=6
	i+=1

def calc_distance(instructie):
	total_distance = 0
	positie = 1 #startpositie
	for i in range(len(instructie)):
		distance = instructie[i] - positie
		if distance <= 0:
			distance +=6
		total_distance += distance
		positie = instructie[i]
		i+=1
	return total_distance


print("Total base distance",calc_distance(data))

sort_order = [1,6,5,4,3,2]
data.sort(key = lambda val: sort_order.index(val))
print("Total longest distance",calc_distance(data))

#Total base distance 3714
#Total longest distance 6097
