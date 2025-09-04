#1
alphabet_patara = []
for alpha in range(ord("a"), ord("z") + 1):
    alphabet_patara.append(chr(alpha))
print(alphabet_patara)

alphabet_didi = []
for alpha in range(ord("A"), ord("Z") + 1):
    alphabet_didi.append(chr(alpha))
print(alphabet_didi)

digits = []
for digit in range(ord("0"), ord("9") + 1):
    digits.append(chr(digit))
print(digits)

import string
symbols = string.punctuation
symbol_list = list(symbols)
print(symbol_list)

import random

while True:
    sigrdze = input("აირჩიე პაროლის სიგრძე(max. ლიმიტი 16 ასო/სიმბოლო): ")
    if sigrdze.isdigit():
        sigrdze = int(sigrdze)
        if 0 < sigrdze <= 16:
            while True:
                elementebi = []
                patara_aso = input("გსურს პაროლში პატარა ლათინური ასოები? (დიახ/არა): ")
                if patara_aso == "დიახ":
                    elementebi += alphabet_patara
                    break
                elif patara_aso == "არა":
                    break
                else:
                    print("ჩაწერე დიახ ან არა")
                    continue
            while True:
                didi_aso = input("გსურს პაროლში დიდი ლათინური ასოები? (დიახ/არა): ")
                if didi_aso == "დიახ":
                    elementebi += alphabet_didi
                    break
                elif didi_aso == "არა":
                    break
                else:
                    print("ჩაწერე დიახ ან არა")
                    continue
            while True:
                cifrebi = input("გსურს პაროლში ციფრები? (დიახ/არა): ")
                if cifrebi == "დიახ":
                    elementebi += digits
                    break
                elif cifrebi == "არა":
                    break
                else:
                    print("ჩაწერე დიახ ან არა")
                    continue
            while True:
                simboloebi = input("გსურს პაროლში სიმბოლოები? (დიახ/არა): ")
                if simboloebi == "დიახ":
                    elementebi += symbol_list
                    break
                elif simboloebi == "არა":
                    break
                else:
                    print("ჩაწერე დიახ ან არა")
                    continue
            if not elementebi:
                print("აირჩიე მინიმუმ ერთი ელემენტი")
                continue
            paroli = ''.join(random.choice(elementebi) for _ in range(sigrdze))
            print(f"თქვენი პაროლი: {paroli}")
            break
        else:
            print("პაროლის სიგრძე უნდა იყოს 1-16 სიგრძის")
            continue
    else:
        print("გთხოვთ შეიყვანოთ რიცხვი")