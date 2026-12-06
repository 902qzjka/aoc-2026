from re import fullmatch

def main (inputfile):
    part1(inputfile)
    #part2(inputfile)

def part1(inputfile):
    file = open(inputfile, "r")
    buttons = file.read().split(' ')
    for i in range(0,len(buttons)):
        buttons[i] = buttons[i].strip("[]")
    starts = []
    #only some buttons are valid starting points
    for button in buttons:
        if fullmatch(r'[1-9]',button):
            starts.append(button)
        if fullmatch(r'[0]->[0-9]',button):
            starts.append(button[3])
    #set only allows for unique elements
    numbers = set()
    for start in starts:
        number = start
        numbers.add(int(number))
        #iterate over the rest of the buttons from the starting points
        for button in buttons:
            number2 = add_button(number,button)
            numbers.add(int(number2))
            for button2 in buttons:
                number3 = add_button(number2,button2)
                numbers.add(int(number3))
    print(sum(numbers))
                
    
def add_button(number,button):
    #print(number,button)
    if fullmatch(r'[0-9]',button):
        return number+button
    elif fullmatch(r'\*[0-9]',button):
        return str(int(number)*int(button[1]))
    elif fullmatch(r'/[0-9]',button):
        return str(int(int(number)/int(button[1])))
    elif fullmatch(r'[0-9]->[0-9]',button):
        return number.replace(button[0],button[3])
    elif fullmatch(r'oct',button):
        return oct(int(number))[2:]
    elif fullmatch(r'bksp',button):
        if len(number) > 1:
            return number[:-1]
        else:
            return "0"
    


