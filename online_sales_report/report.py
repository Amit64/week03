import shop_utils

orders = [
    {
        "id": 101,
        "customer": "Rafi",
        "district": "Dhaka",
        "items": [
            {"name": "T-shirt", "price": 350, "qty": 2},
            {"name": "Cap", "price": 200, "qty": 1}
        ]
    },
    {
        "id": 102,
        "customer": "Nila",
        "district": "Chattogram",
        "items": [
            {"name": "Panjabi", "price": 1200, "qty": 1}
        ]
    },
    {
        "id": 103,
        "customer": "Rafi",
        "district": "Dhaka",
        "items": [
            {"name": "T-shirt", "price": 350, "qty": 1},
            {"name": "Panjabi", "price": 1200, "qty": 1}
        ]
    },
    {
        "id": 104,
        "customer": "Tania",
        "district": "Sylhet",
        "items": [
            {"name": "Cap", "price": 200, "qty": 3}
        ]
    },
    {
        "id": 105,
        "customer": "Nila",
        "district": "Chattogram",
        "items": [
            {"name": "T-shirt", "price": 350, "qty": 4}
        ]
    }
]


total_sales = 0
total_delivery = 0

product_sales = {}
district_sales = {}
customer_sales = {}

districts = set()


print("---------ORDER DETAILS")

for order in orders:

    order_id = order["id"]
    customer = order["customer"]
    district = order["district"]

    
    product_total = shop_utils.order_total(order)
    delivery = shop_utils.delivery_charge(district)
    grand_total = product_total + delivery

    
    total_sales += product_total
    total_delivery += delivery

    
    districts.add(district)

    
    for item in order["items"]:

        product_name = item["name"]
        quantity = item["qty"]
        price = item["price"]

        if product_name not in product_sales:
            product_sales[product_name] = {
                "qty": 0,
                "total": 0
            }

        product_sales[product_name]["qty"] += quantity
        product_sales[product_name]["total"] += price * quantity

    
    if district not in district_sales:
        district_sales[district] = 0

    district_sales[district] += product_total

    
    if customer not in customer_sales:
        customer_sales[customer] = 0

    customer_sales[customer] += product_total

    
    print(f"\nOrder ID: #{order_id}")
    print(f"Customer: {customer}")
    print(f"Product Price: ৳{product_total}")
    print(f"Delivery Charge: ৳{delivery}")
    print(f"Total Amount: ৳{grand_total}")



total_collection = total_sales + total_delivery

print("\n---------SALES SUMMARY")
print(f"Total Product Sales: ৳{total_sales}")
print(f"Total Delivery Charge: ৳{total_delivery}")
print(f"Total Collection: ৳{total_collection}")


print("\n----------PRODUCT SALES")

for name, data in product_sales.items():
    print(
        f"{name}: {data['qty']} pieces | "
        f"৳{data['total']}"
    )

print("\n----------SALES")

for district, amount in district_sales.items():
    print(f"{district}: ৳{amount}")

best_district = max(district_sales, key=district_sales.get)

print(f"Best Selling District: {best_district}")


best_customer = max(customer_sales, key=customer_sales.get)

print("\nBest Customer:")
print(f"{best_customer}: ৳{customer_sales[best_customer]}")


largest_order = max(
    orders,
    key=shop_utils.order_total
)

print("\n--------LARGEST ORDER")
print(f"Order ID: #{largest_order['id']}")
print(f"Order Amount: ৳{shop_utils.order_total(largest_order)}")



print("\n--------DISTRICT COUNT")
print(f"Total Unique Districts: {len(districts)}")
print(f"Districts: {districts}")
