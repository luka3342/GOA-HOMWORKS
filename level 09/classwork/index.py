# #1

# number = 10

# if number > 0:
#     print("Positive")
# elif number < 0:
#     print("Negative")
# else:
#     print("Zero")
    
    
#     #2
#     age = 12

# if age >= 13:
#     print("Adult")
# else:
#     print("Minor")
    
#     #3
#     grade = 85

# if grade < 0 or grade > 100:
#     print("Invalid grade")
# elif grade >= 90:
#     print("A")
# elif grade >= 80:
#     print("B")
# elif grade >= 70:
#     print("C")
# elif grade >= 60:
#     print("D")
# else:
#     print("F")
    
    
    
    
    
    #davaleba 01
    
    
    day = int(input("შეიყვანეთ რიცხვი (1-7): "))

days = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

if 1 <= day <= 7:
    print(days[day])
else:
    print("Invalid day")
    
    
    #include <iostream>
using namespace std;

int main() {
    int day;
    cout << "შეიყვანეთ რიცხვი (1-7): ";
    cin >> day;

    switch (day) {
        case 1: cout << "Monday\n"; break;
        case 2: cout << "Tuesday\n"; break;
        case 3: cout << "Wednesday\n"; break;
        case 4: cout << "Thursday\n"; break;
        case 5: cout << "Friday\n"; break;
        case 6: cout << "Saturday\n"; break;
        case 7: cout << "Sunday\n"; break;
        default: cout << "Invalid day\n"; break;
    }

    return 0;
}


#davaleba 02

price = float(input("შეიყვანეთ პროდუქტის საწყისი ფასი (ლარი): "))

if price > 500:
    discount_rate = 0.20
elif price >= 200:
    discount_rate = 0.10
else:
    discount_rate = 0.0

discount_amount = price * discount_rate
final_price = price - discount_amount

print(f"ფასდაკლება: {int(discount_rate * 100)}% ({discount_amount:.2f} ლარი)")
print(f"საბოლოო ფასი: {final_price:.2f} ლარი")

#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    double price, discountRate = 0.0;
    cout << "შეიყვანეთ პროდუქტის საწყისი ფასი (ლარი): ";
    cin >> price;

    if (price > 500) {
        discountRate = 0.20;
    } else if (price >= 200) {
        discountRate = 0.10;
    } else {
        discountRate = 0.0;
    }

    double discountAmount = price * discountRate;
    double finalPrice = price - discountAmount;

    cout << fixed << setprecision(2);
    cout << "ფასდაკლება: " << (int)(discountRate * 100) << "% (" << discountAmount << " ლარი)\n";
    cout << "საბოლოო ფასი: " << finalPrice << " ლარი\n";

    return 0;
}

#davaleba 03


n = int(input("შეიყვანეთ მთელი რიცხვი: "))

if n % 2 == 0:
    print("Even")
else:
    print("Odd")
    
    #include <iostream>
using namespace std;

int main() {
    int n;
    cout << "შეიყვანეთ მთელი რიცხვი: ";
    cin >> n;

    if (n % 2 == 0) {
        cout << "Even\n";
    } else {
        cout << "Odd\n";
    }

    return 0;
}
    
    
    