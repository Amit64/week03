khata = {}

def add_due(khata, name, amount):

    if amount <= 0:
        return "টাকার পরিমাণ ০-এর বেশি হতে হবে"

    if name in khata:
        khata[name] += amount
    else:
        khata[name] = amount

    return khata[name]

def pay(khata, name, amount=None):

    if name not in khata:
        return "এই নামে কোনো বাকি নেই"

    if amount is not None and amount <= 0:
        return "টাকার পরিমাণ ০-এর বেশি হতে হবে"

    current_due = khata[name]


    if amount is None:
        amount = current_due


    if amount > current_due:
        change = amount - current_due
        del khata[name]
        return change


    khata[name] -= amount


    if khata[name] == 0:
        del khata[name]

    return 0



def total_due(khata):

    return sum(khata.values())


def top_debtor(khata):

    if not khata:
        return None

    name = max(khata, key=khata.get)

    return (name, khata[name])



def report(khata):

    print("\n------- DIGITAL BAKI KHATA -------")

    if not khata:
        print("খাতায় কোনো বাকি নেই")
    else:
        for name, amount in khata.items():
            print(f"{name:<10} : ৳{amount}")

        print("----------------------------------")
        print(f"মোট বাকি : ৳{total_due(khata)}")

    print("----------------------------------")


add_due(khata, "রহিম", 500)
add_due(khata, "করিম", 1200)
add_due(khata, "রহিম", 300)
add_due(khata, "সুমি", 450)

print("\nKarim pays 700")
print("Change:", pay(khata, "করিম", 700))
print("\nSumi pays full due")
print("Change:", pay(khata, "সুমি"))
print("\nRahim pays 1000")
print("Change:", pay(khata, "রহিম", 1000))
khata = {"করিম": 500}
print("\nJamal pays 100")
print("return:", pay(khata, "জামাল", 100))
print("\nAdding invalid amount:")
print(add_due(khata, "রহিম", -50))
report(khata)
