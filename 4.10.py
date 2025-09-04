#10
inpt = input("დაწერე წინადადება: ")
word = inpt.split()
mydict = {}
for w in word:
    mydict[w] = (len(w))
print(mydict)