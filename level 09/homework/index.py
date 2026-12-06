num = float(input("შეიყვანეთ რიცხვი: "))

if num > 0:
    print("ეს რიცხვი დადებითი რიცხვია")
elif num < 0:
    print("ეს რიცხვი უარყოფითი რიცხვია")
else:
    print("ეს რიცხვი ნულია")
    
    
    
    
    age = int(input("შეიყვანეთ თქვენი ასაკი: "))

if age < 0:
    print("არასწორი ინფო")
elif age <= 12:
    print("ბავშვი ხარ")
elif age <= 19:
    print("მოზარდი/თინეიჯერი ხარ")
elif age <= 64:
    print("ზრდასრული ხართ")
elif age <= 120:
    print("ხანში შესული ხართ")
else:
    print("გურუ ან ჯადოქარი")
    
    
    
    
    
    num1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
num2 = float(input("შეიყვანეთ მეორე რიცხვი: "))
num3 = float(input("შეიყვანეთ მესამე რიცხვი: "))

if num1 >= num2 and num1 >= num3:
    print("უდიდესი რიცხვია:", num1)
elif num2 >= num1 and num2 >= num3:
    print("უდიდესი რიცხვია:", num2)
else:
    print("უდიდესი რიცხვია:", num3)
    
    
    
    
    
    
    day = int(input("შეიყვანეთ რიცხვი 1-დან 7-ის ჩათვლით: "))

if day == 1:
    print("ორშაბათი")
elif day == 2:
    print("სამშაბათი")
elif day == 3:
    print("ოთხშაბათი")
elif day == 4:
    print("ხუთშაბათი")
elif day == 5:
    print("პარასკევი")
elif day == 6:
    print("შაბათი")
elif day == 7:
    print("კვირა")
else:
    print("არ ვიცი ეგ რა დღეა")
    
    
    
    
    
    
    num = float(input("შეიყვანეთ რიცხვი: "))

if num > 50:
    print(num * 5)
else:
    print(num ** 2)
    
    
    
    
    
    password = input("შეიყვანეთ პაროლი: ")

if password == "goa123":
    print("Password is correct!")
else:
    print("Incorrect password!")