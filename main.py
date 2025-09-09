#1
text = {
    1: "Iphone",
    2: "Samsung",
    3: "Xiomi",
    4: "Redme",
    5: "Nokia"
}
print(text)
#2
son = int(input("1 dan 5 gacha key kiriting: "))  
son1 = text.get(son)
print(son1)
#3
text.pop(4)
print(text)
#4
print(text.keys())
print(text.values())
#5
print("Barcha elementlar:")
for key, value in text.items():
    print(key,value)