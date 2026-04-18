while True:
    Expenses_Categories = [
        [1,"Food & Drinks","e.g. Lunch, snacks, coffee"],
        [2,"Transportation","Bus, jeepney, ride-share"],
        [3,"Mobile / Internet","Load, data plan, WiFi top-up"],
        [4,"School Supplies","Notebook, pen, bond paper"],
        [5,"Entertainment","Games, movies, hangout"]
    ]
    Students_Name =  input("Enter your name: ")
    Weekly_Budget = float(input("Enter your weekly budget: "))
    print("""
    =====================================================
    ================ Expenses Categories ================
    =====================================================
    """)
    print("#  Category                  Example")
    for Expenses_Categories in Expenses_Categories:
        print(f"{Expenses_Categories[0]:<2} {Expenses_Categories[1]:<25} {Expenses_Categories[2]:>3}")
    category = []
    print("======================================================")
    # for category_slot in range(1, 5):
    #     print(f"---Category #{category_slot}---")
    #     Expense = input("Category (1-5, or 0 to skip): ")
    #     if not Expense.strip().isdigit():
    #         print("Invalid input. Skipping this order slot.")
    #         continue

    #     item_num = (Expense)
    #     if item_num == 0:
    #         print("Skipped.")
    #         continue
    #     orders = []

    for category_slot in range(1, 5):
        print(f"---Category #{category_slot}---")
        Expense = input("Category (1-5, or 0 to skip): ")
        if not Expense.strip().isdigit():
            print("Invalid input. Skipping this category slot.")
            continue

        item_num = (Expense)
        if item_num == 0:
            print("Skipped.")
            continue
        orders = []
        log = [E for E in Expenses_Categories if E[0] == item_num]
        if not log:
            print("Invalid Expenses Categories. Skipping this order slot.")
            continue

        item = log[0]
        item_paid = input("Enter item bought: ")
        amount_spent = float(input("Enter Amont Spent: "))
        total_spent = item[2] * item_paid
        orders.append({
            "item_num": item[0],
            "name": item[1],
            "price": item[2],
            "item_paid": item_paid,
            "subtotal": total_spent,
        })

    print("======================================================")
    spending_cap = 0.3
    overbudget = Weekly_Budget * spending_cap
    print("""
    ===============================================
                    Weekly Expense Log
    ===============================================
    """)
    print(f"Weekly Budget: P{Weekly_Budget}")

            