def palindrome(sityva):
    return sityva == sityva[::-1]



while True:
    user_input = input("შეიყვანე სიტყვა: ")
    if palindrome(user_input):
        print("სიტყვა პალინდრომია")
    else:
        diff = 0
        asoebi = list(user_input)
        for i in range(len(user_input) // 2):
            if asoebi[i] != asoebi[len(user_input) - i - 1]:
                diff += 1
                asoebi[len(user_input) - i - 1] = asoebi[i]
        if diff == 1:
            print(f"პალინდრომი გახდა {''.join(asoebi)}")
        elif diff > 1:
            print("პალინდრომი არ მიიღება")
            break