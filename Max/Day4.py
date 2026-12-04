f=open("Day4data.txt")
file = f.read().splitlines()

def key_finder(code):
	found = False
	barcode = list(code)
	instr=1
	while found is False:
		i=0
		key = [barcode[0]]
		while i < len(barcode)-instr:
			if barcode[i+instr]!=key[i%instr] and barcode[i+instr]!='?':
				if key[i%instr] == '?':
					key[i%instr] = barcode[i+instr]
				else:
					instr+=1
					key = barcode[0:instr]
					i=0
			else:
				i+=1

		found=True
	return instr

total_instr=0
for line in file:
	total_instr+=key_finder(line)

instr_long=key_finder(''.join(file))

print('losse barcodes totaal instructies:',total_instr)
#8041

print('een lange barcode instructies:',instr_long)
#1601
