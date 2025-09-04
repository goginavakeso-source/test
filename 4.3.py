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

#3
fibonacci_numbers = [0, 1]
seria = input("შეიყვანეთ რიცხვი: ")
if seria.isdigit():
    seria = int(seria)
else:
    print("გთხოვთ, შეიყვანოთ რიცხვი.")
while len(fibonacci_numbers) < seria:
    fibonacci_numbers.append(fibonacci_numbers[-1] + fibonacci_numbers[-2])
print("ფიბონაჩის სერია: ", fibonacci_numbers)