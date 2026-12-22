# Global ცვლადი არის ცვლადი, რომელიც ფუნქციის გარეთ იქმნება
# და მისი გამოყენება შესაძლებელია კოდის სხვადასხვა ადგილას.

# Local ცვლადი არის ცვლადი, რომელიც ფუნქციის შიგნით იქმნება
# და მხოლოდ ამ ფუნქციის შიგნით გამოიყენება.
def vowel_count():
    text = input("Enter text: ")
    vowels = "აეიოუAEIOUaeiou"
    count = 0

    for char in text:
        if char in vowels:
            count += 1

    print(count)

vowel_count()

def parking_fee_calculator():
    hours = int(input("Enter hours: "))

    if hours <= 1:
        fee = 2
    elif hours <= 10:
        fee = 2 + (hours - 1)
    else:
        fee = 12

    print(fee)

parking_fee_calculator()


def username_validator():
    username = input("Enter username: ")

    if len(username) < 5:
        print("Username is too short")
    elif " " in username:
        print("Username cannot contain spaces")
    elif username[0].isdigit():
        print("Username cannot start with a number")
    else:
        print("Username is valid")

username_validator()


def electricity_bill_calculator():
    units = int(input("Enter electricity units: "))

    if units <= 100:
        bill = units * 0.5
    elif units <= 200:
        bill = 100 * 0.5 + (units - 100) * 0.8
    else:
        bill = 100 * 0.5 + 100 * 0.8 + (units - 200) * 1.2

    print(bill)

electricity_bill_calculator()