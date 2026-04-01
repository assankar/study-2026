
mydict = {0:0, 1:1}
largestN = 1

def calculatefib(n):
    global largestN
    while (n != largestN):
        temp = mydict.get(largestN) + mydict.get(largestN-1)
        mydict[largestN+1] = temp
        # print (mydict)
        largestN = largestN+1


def nthfibonacci(n):
    if n in mydict.keys():
        return mydict.get(n)
    else:
        calculatefib(n)
        return mydict.get(n)
    

def nthfibonacciwithO1spacecomplexity(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    temp = 0
    temp2 = 1
    temp3 = 0
    counter = 1
    while (counter != n):
        counter = counter + 1
        temp3 = temp + temp2 # 1 2 3 5
        temp = temp2         # 1 1 2
        temp2 = temp3        # 1 2 3

    return temp2


print (nthfibonacci(5))
print (nthfibonacciwithO1spacecomplexity(5))
print (nthfibonacciwithO1spacecomplexity(4))