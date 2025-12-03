import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Khata: Taghsim bar sefr momken nist"
    return a / b


def nth_root(a, n):
    if n == 0:
        return "Khata: Rishe sefroom tarif nashode ast"
    if a < 0 and n % 2 == 0:
        return "Khata: Rishe zoj adad manfi tarif nashode ast"
    return a ** (1 / n)


def remainder(a, b):
    if b == 0:
        return "Khata: Taghsim bar sefr momken nist"
    return a % b


def factorial(n):
    if n < 0:
        return "Khata: Factorial adad manfi tarif nashode ast"
    if not float(n).is_integer():
        return "Khata: Factorial faghat baraye adad sahih tarif shode ast"
    return math.factorial(int(n))


def absolute(n):
    return abs(n)


def floor(n):
    return math.floor(n)


def decimal_part(n):
    return n - math.floor(n)


def main():
    print("Mashin Hesab Pishrafte")
    print("------------------")

    while True:
        print("\nAmaliyat haye mojood:")
        print("1. Jam")
        print("2. Tafrigh")
        print("3. Zarb")
        print("4. Taghsim")
        print("5. Rishe n-om")
        print("6. Baghi mande taghsim")
        print("7. Factorial")
        print("8. Ghadr motlagh")
        print("9. Joz sahih")
        print("10. Joz ashari")
        print("0. Khoruj")

        choice = input("\nLotfan shomare amaliyat morede nazar ra vared konid: ")

        if choice == "0":
            print("Khoda Hafez!")
            break

        if choice not in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]:
            print("Khata: Gozineh namotabar")
            continue

        try:
            if choice in ["7", "8", "9", "10"]:
                num = float(input("Lotfan adad ra vared konid: "))
                if choice == "7":
                    result = factorial(num)
                elif choice == "8":
                    result = absolute(num)
                elif choice == "9":
                    result = floor(num)
                else:
                    result = decimal_part(num)
            else:
                a = float(input("Lotfan adad aval ra vared konid: "))
                if choice == "5":
                    n = float(input("Lotfan daraje rishe ra vared konid: "))
                    result = nth_root(a, n)
                else:
                    b = float(input("Lotfan adad dovom ra vared konid: "))
                    if choice == "1":
                        result = add(a, b)
                    elif choice == "2":
                        result = subtract(a, b)
                    elif choice == "3":
                        result = multiply(a, b)
                    elif choice == "4":
                        result = divide(a, b)
                    else:  # choice == "6"
                        result = remainder(a, b)

            print(f"Nateje: {result}")

        except ValueError:
            print("Khata: Lotfan adad motabar vared konid")
        except Exception as e:
            print(f"Khata: {str(e)}")


if __name__ == "__main__":
    main()
