f=open("Day4data.txt")
file = f.read().splitlines()

def key_finder(code):
	found = False
	barcode = list(code)
	key_length=1
	while found is False:
		i=0
		key = [barcode[0]]
		while i < len(barcode)-key_length:
			if barcode[i+key_length]!=key[i%key_length] and barcode[i+key_length]!='?':
				if key[i%key_length] == '?':
					key[i%key_length] = barcode[i+key_length]
					i+=1
				else:
					instr+=1
					key = barcode[0:key_length]
					i=0
			else:
				i+=1

		found=True
	return key_length

total_instr=0
for line in file:
	total_instr+=key_finder(line)

instr_long=key_finder(''.join(file))

print('losse barcodes totaal instructies:',total_instr)
#8041

print('een lange barcode instructies:',instr_long)
#1601
