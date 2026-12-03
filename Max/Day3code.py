f = open("Day3.1data.txt")
file = f.read().splitlines()

data = ['' for _ in range(len(file))]

for i in range(len(file)):
	data[i]=list(file[i])

length=len(data)
grid_counter=0
grid_counter_rot = 0

for i in range(length-1):
	for k in range(length-1):
		#square grid counter
		if data[i][k] == '#':
			#making sure I test over the correct squares(that are not out of range)
			if i<=k:
				testrange=length-k-1
			else:
				testrange=length-i-1
			for s in range(testrange):
				if data[i][k+s+1]== '#' and data[i+s+1][k]== '#' and data[i+s+1][k+s+1]== '#':
					grid_counter+=1

			#rotated and straight grid counter
			for s in range(length): #s = size of square
				if k+s+1<=length: #how I rotate, the 'k' coordinate stays constant so if this is larger, that size grid will never fit starting at the current location
					for r in range(s): #r = rotation amount
						if s+i-r<length and i-r>=0: #checking if the rotation is still inside the total grid
							if data[i-r][k+(s)-r]== '#' and data[i+(s)-r][k+r]== '#' and data[i+(s)-2*r][k+(s)]== '#':
								grid_counter_rot+=1
				else:
					break

print("Number of square grids",grid_counter)
#Grids=413

print("Number of total grids",grid_counter_rot)
#Grids=2467
