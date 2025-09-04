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

while True:
    length = 0
    cifrebi = 0
    symbols = 0
    total_symbols = 0
    smalllet = 0
    capscore = 0
    seen_chars = []
    norep = 0
    paroli = input("შეიყვანე პაროლი: ")
    if 1 < len(paroli) < 8:
        length = 1
    elif 8 <= len(paroli) < 12:
        length = 2
    elif len(paroli) >= 12:
        length = 3
    total_digits = sum(d.isdigit() for d in paroli)
    if 0 < total_digits < 3:
        cifrebi = 1
    elif total_digits >= 3:
        cifrebi = 2
    else:
        cifrebi = 0
    for _ in paroli:
        if _ in alphabet_patara:
            smalllet = 1
        if _ in alphabet_didi:
            capscore = 1
        if _ not in seen_chars:
            seen_chars.append(_)
        if _ in symbol_list:
            total_symbols += 1
    if 0 < total_symbols < 3:
        symbols = 1
    elif total_symbols >= 3:
        symbols = 2
    else:
        symbols = 0
    if len(paroli) > len(seen_chars):
        norep = 0
    else:
        norep = 1

    overallscore = length + cifrebi + symbols + capscore + smalllet + norep
    if overallscore <= 5:
        strength = "weak"
    elif overallscore < 8:
        strength = "medium"
    else:
        strength = "strong"
    print(f"თქვენი პაროლის '{paroli}' შეფასება: {overallscore}, {strength}")
    break