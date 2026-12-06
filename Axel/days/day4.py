def main (inputfile):
    part1(inputfile)
    part2(inputfile)

#cry. actually still crashes lmao. last print before the crash is the answer 
def part2(inputfile):
    file = open(inputfile, "r")
    line = "".join(file.read().splitlines())
    total = 0
    #print(lines)
    instr_needed = 1
    instr_found = False
    while(not instr_found):
        split_line = [line[i:i+instr_needed] for i in range(0,len(line),instr_needed)]
        
        #print(split_line)
        print(instr_needed)


        if not fill_str(split_line[0],split_line[1:]):
            instr_needed += 1
        else: 
            instr_found = True
            total += instr_needed
            #print("done",instr_needed,split_line)
    print(total)

def part1(inputfile):
    file = open(inputfile, "r")
    lines = file.read().splitlines()
    total = 0
    for line in lines:
        instr_needed = 1
        instr_found = False
        #divide inputline into even parts of increasing length
        while(not instr_found):
            split_line = [line[i:i+instr_needed] for i in range(0,len(line),instr_needed)]
            if not fill_str(split_line[0],split_line[1:]):
                instr_needed += 1
            else: 
                instr_found = True
                total += instr_needed
    print(total)

#recursively fill in the '?' in the first substring
def fill_str(str,subs) -> bool:
    #print(str,subs)
    if not loose_check(str,subs):
        return False
    elif '?' in str:
        #print("yep een ?")
        for i in range(0,len(str)):
            #print(str,i)
            if str[i] == '?':
                for instr in 'roygbv':
                    temp = list(str)
                    temp[i] = instr
                    str = "".join(temp)        
                    if fill_str(str,subs):
                        return True
    else:
         return match_substrings(str,subs)
    return False

#try match the first substring with the rest of the strings
def match_substrings(str1,substrings) -> bool:
    #print(str1,substrings)
    for i in range(0,len(str1)):
        for subs in substrings:
            if len(subs) > i:
                if str1[i] != subs[i] and subs[i] != '?':
                    #print(str1[0][i],subs[i], "false!")
                    return False
    return True

#matches but ignores '?' for earlier checks
def loose_check(str1,substrings) -> bool:
    for i in range(0,len(str1)):
        if str1[i] != '?':
            for subs in substrings:
                if len(subs) > i and subs[i] != '?':
                    if str1[i] != subs[i]:
                        #print(str1[0][i],subs[i], "false!")
                        return False
    return True
