def sivrceaso(text):
    return "".join(char for char in text if char.isalpha() or char.isspace())

teqsti = input("შეიყვანე ტექსტი: ")
print(sivrceaso(teqsti))