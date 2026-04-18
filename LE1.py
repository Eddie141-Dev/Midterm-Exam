# This was just put here for me as reference for the mid-term exam.
# This is not meant to be reviewed in part of my mid-exam, but is just used here for reference.
while True:
    items = [
        [1, "Phone Stand", 30],
        [2, "USB Cable", 25],
        [3, "Screen Wiper", 15],
        [4, "Earbuds", 45],
        [5, "Webcam Cover", 20]
    ]

    print("=== PRICE LIST ===")
    print("#  Item           Price")
    for item in items:
        print(f"{item[0]:<2} {item[1]:<14} P{item[2]:>3}")
    print("==================")

    cashier = input("Enter cashier name: ")
    customer = input("Enter customer name: ")

    orders = []

    for order_slot in range(1, 4):
        print(f"Order #{order_slot}")
        Add_to_Cart = input("Enter item number (1-5, or 0 to skip): ")
        if not Add_to_Cart.strip().isdigit():
            print("Invalid input. Skipping this order slot.")
            continue

        item_num = int(Add_to_Cart)
        if item_num == 0:
            print("Skipping this order slot.")
            continue

        matching = [i for i in items if i[0] == item_num]
        if not matching:
            print("Invalid item number. Skipping this order slot.")
            continue

        item = matching[0]
        qty = input("Enter quantity: ")
        if not qty.strip().isdigit():
            print("Invalid quantity. Skipping this order slot.")
            continue

        qty = int(qty)
        if qty <= 0:
            print("Quantity must be positive. Skipping this order slot.")
            continue

        subtotal = item[2] * qty
        orders.append({
            "item_num": item[0],
            "name": item[1],
            "price": item[2],
            "qty": qty,
            "subtotal": subtotal,
        })

    subtotal = sum(o["subtotal"] for o in orders)

    discount = 0
    if subtotal >= 100:
        discount = subtotal * 0.10

    total = subtotal - discount

    print("\n=== PAYMENT ===")
    paid_amount = input("Amount paid: P")
    paid_amount = paid_amount.strip()
    if not paid_amount.isdigit():
        print("Invalid amount paid. Please enter a valid number.")
        break
    paid = float(paid_amount)
    change = 0.0
    if paid < total:
        print("Amount paid is not enough. Cannot compute change.")
        break
    if paid >= total:
        change = paid - total
    print("===================== RECEIPT =====================")
    print("emut")
    print(f"Cashier: {cashier}")
    print(f"Customer: {customer}")
    print("---------------------------------------------------")
    print(f"{'Item':<15}{'Qty':>3} {'Price':>7} {'Subtotal':>10}")
    for o in orders:
        print(f"{o['name']:<15}{o['qty']:>3} P{o['price']:>6.2f} P{o['subtotal']:>9.2f}")
    print("---------------------------------------------------")
    print(f"{'Subtotal:':<27} P{subtotal:>9.2f}")
    if discount > 0:
        print(f"{'Techie Discount (10%):':<27} P-{discount:>8.2f}")
    print(f"{'Total:':<27} P{total:>9.2f}")
    print(f"{'Amount Paid:':<27} P{paid:>9.2f}")
    if paid >= total:
        print(f"{'Change:':<27} P{change:>9.2f}")
    print("===================================================")
    again = input("Do you want to process another transaction? (y/n): ")
    if again.lower() == 'n':
        break
    else:
        continue
