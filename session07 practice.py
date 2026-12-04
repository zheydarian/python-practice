#  حل تمرین 6 با عملگرهای منطقی


number = int(int(input("enter number : ")))
result = False

if number % 3 == 0 or number % 5 == 0 :
    result = True

if result :
    print("good")

#  حل تمرین 7 با عملگرهای منطقی

price = float(input("enter price : "))
z = bool(int(input("enter cod 0 or 1 : ")))
b = bool(int(input("enter cod 0 or 1 : ")))
result = False

if age >= 18 and not(b) and price >= 30 or price >= 15 :
    result = True

if result :
    print("good")
