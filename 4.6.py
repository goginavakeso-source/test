mydict = {"კლებადობით": 1, "ზრდადობით": 2, "რედნომად": 3, "მხოლოდ უნიკალური ელემენტები": 4}

while True:
    ricxvebi = input("შეიყვანე რიცხვები გამოტოვებით: ").split()
    ricxvi = [int(x) for x in ricxvebi]

    print("აირჩიე სასურველი სორტირება:")
    for key, value in mydict.items():
        print(f"{key}: {value}")

    dalageba = input("აირჩიე შესაბამისი ციფრი: ")
    if not dalageba.isdigit() or int(dalageba) not in mydict.values():
        print("ჩაწერე 1-4 შესაბამისი ციფრი")
        continue
    dalageb = int(dalageba)

    if dalageb == 1:
        ricxvi.sort(reverse=True)
        print(ricxvi)
        break
    elif dalageb == 2:
        ricxvi.sort()
        print(ricxvi)
        break
    elif dalageb == 3:
        random.shuffle(ricxvi)
        print(ricxvi)
        break
    elif dalageb == 4:
        ricxvi = (list(set(ricxvi)))
        print(ricxvi)
        break