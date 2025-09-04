#9

inp = input("შეიყვანე წინადადება: ")
words = inp.split()
count = {}
for word in words:
    count[word] = count.get(word, 0) + 1
max_count = max(count.values())
most_common = []
for w in count:
    if count[w] == max_count:
        most_common.append(w)
print(f"ყველაზე ხშირად მეორდება {most_common}")