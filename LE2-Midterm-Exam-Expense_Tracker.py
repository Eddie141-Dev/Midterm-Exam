while True:
    Expenses_Categories = [
        [1,"Food & Drinks","e.g. Lunch, snacks, coffee"],
        [2,"Transportation","Bus, jeepney, ride-share"],
        [3,"Mobile / Internet","Load, data plan, WiFi top-up"],
        [4,"School Supplies","Notebook, pen, bond paper"],
        [5,"Entertainment","Games, movies, hangout"]
    ]
    Students_Name =  input("Enter your name: ")
    Weekly_Budget = int(input("Enter your weekly budget: "))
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
    for category_slot in range(1, 5):
        print(f"---Category #{category_slot}---")
        Expense = input("Category (1-5, or 0 to skip): ")
        if not Expense.strip().isdigit():
            print("Invalid input. Skipping this order slot.")
            continue

        item_num = int(Expense)
        if item_num == 0:
            print("Skipped.")
            continue

        item_paid = input("Enter item bought: ")
        amount_spent = input("Enter Amont Spent: ")
    print("======================================================")
    log = [i for i in Expenses_Categories if i[0] == item_num]
    spending_cap = 0.3
    overbudget = Weekly_Budget * spending_cap
    if amount_spent >= overbudget:
        print("")
            