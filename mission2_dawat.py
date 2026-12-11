bor_pokkho = [
    "রহিম চাচা",
    "করিম মামা",
    "সুমি খালা",
    "জামাল ভাই",
    "রহিম চাচা",
    "নাসির স্যার"
]

kone_pokkho = [
    "সুমি খালা",
    "নাসির স্যার",
    "রুবি আপা",
    "তানভীর",
    "রুবি আপা"
]


hall = ("শাপলা কমিউনিটি সেন্টার", 25)


plate_price = 350

def find_duplicates(lst):
    seen = set()
    duplicates = set()

    for name in lst:
        if name in seen:
            duplicates.add(name)
        else:
            seen.add(name)

    return duplicates


def clean(lst):
    return sorted(set(lst))


bor_clean = clean(bor_pokkho)
kone_clean = clean(kone_pokkho)


bor_set = set(bor_clean)
kone_set = set(kone_clean)

all_guests = bor_set | kone_set

common_guests = bor_set & kone_set

only_bor = bor_set - kone_set

only_kone = kone_set - bor_set

total_cards = len(all_guests)

def total_guests(cards, per_card=4):
    return cards * per_card

name, capacity = hall

guests_4 = total_guests(total_cards)
guests_3 = total_guests(total_cards, per_card=3)

#output
print("-------WEDDING INVITATION-------")

print("\nGroom's family duplicates:", find_duplicates(bor_pokkho))
print("Bride's family duplicates:", find_duplicates(kone_pokkho))

print("\nGroom's family:", bor_clean)
print("Bride's family:", kone_clean)

print("\nTotal cards:", total_cards)

print("\nCommon guests:", sorted(common_guests))
print("Only groom's family:", sorted(only_bor))
print("Only bride's family:", sorted(only_kone))

print("\nWith 4 guests per card:")
print("Total Guests:", guests_4)

if guests_4 > capacity:
    extra = guests_4 - capacity
    print(f"{name}-এ {extra} জন বেশি হয়ে যাচ্ছে")
else:
    empty_seats = capacity - guests_4
    print(f"{empty_seats}টা সিট খালি থাকবে")


food_cost_4 = guests_4 * plate_price
print("Food Cost: ৳", food_cost_4)

print("\nWith 3 guests per card:")
print("Total Guests:", guests_3)

if guests_3 > capacity:
    extra = guests_3 - capacity
    print(f"{name}-এ {extra} জন বেশি হয়ে যাচ্ছে ⚠️")
else:
    empty_seats = capacity - guests_3
    print(f"{empty_seats}টা সিট খালি থাকবে")

food_cost_3 = guests_3 * plate_price
print("Food Cost: ৳", food_cost_3)


# If we altter this code like "hall[1] = 30",
# it will give TypeError because tuple values cannot be changed.
