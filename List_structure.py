l = []
while True:
    c = int(input('''
        1 To Push Element
        2 to Pop Element
        3 for Front Element
        4 for Rare Element
        5 for Display Queue
        6 for Exit    
        '''))
    if c == 1:
        a = input("Enter Value to Push: ")
        l.append(a)
        print(l)
    elif c == 2:
        if len(l) == 0:
            print("Your Queue is empty")
        else:
            del l[1]
            print(l)
    elif c == 3:
        if len(l) == 0:
            print("Your Queue is empty")
        else:
            print(l)
            print(l[1])
    elif c == 4:
        if len(l) == 0:
            print("Your Queue is empty")
        else:
            print(l)
            print(l[-1])

    elif c == 5:
        if len(l) == 0:
            print("Your Queue is empty")
        else:
            print("Your Queue is :-", l)
    else:
        break
11
11
