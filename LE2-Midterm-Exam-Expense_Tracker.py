while True:
    Expenses_Categories = [
        [1, "Food & Drinks", "e.g. Lunch, snacks, coffee"],
        [2, "Transportation", "Bus, jeepney, ride-share"],
        [3, "Mobile / Internet", "Load, data plan, WiFi top-up"],
        [4, "School Supplies", "Notebook, pen, bond paper"],
        [5, "Entertainment", "Games, movies, hangout"]
    ]

    Students_Name = input("Enter your name: ")
    Weekly_Budget = float(input("Enter your weekly budget: "))
    
    print("""
    =====================================================
    ================ Expenses Categories ================
    =====================================================
    """)
    print("#  Category                  Example")
    for category in Expenses_Categories:
        print(f"{category[0]:<2} {category[1]:<25} {category[2]}")

    orders = []
    print("======================================================")
    
    for entry_num in range(1, 5):
        print(f"\n--- Expense Entry #{entry_num} ---")
        category_input = input("Category (1-5, or 0 to skip): ")
        
        if not category_input.strip().isdigit():
            print("Invalid input. Skipping this entry.")
            continue
        
        category_num = int(category_input)
        
        if category_num == 0:
            print("Skipped.")
            continue
        
        if category_num < 1 or category_num > 5:
            print("Invalid category number. Skipping this entry.")
            continue

        selected_category = Expenses_Categories[category_num - 1]
        item_description = input("Enter item bought: ")
        amount_spent = float(input("Enter amount spent: "))
        if amount_spent < 0:
            print("Invalid amount. Skipping this entry.")
            continue
        
        high_expense_threshold = Weekly_Budget * 0.25
        is_high_expense = amount_spent >= high_expense_threshold
        orders.append({
            "seq_num": len(orders) + 1,
            "category_num": category_num,
            "category_name": selected_category[1],
            "description": item_description,
            "amount": amount_spent,
            "is_high_expense": is_high_expense
        })

    total_spent = sum(order["amount"] for order in orders)
    remaining_balance = Weekly_Budget - total_spent
    
    if remaining_balance >= 0:
        budget_status = "You are within your weekly budget! Keep it up. :))"
    else:
        budget_status = "Overspent >:((! Reduce spending. Gastador Ka!! >:("

    print("\n" + "=" * 60)
    print("                   Weekly Expense Log                   ")
    print("=" * 60)
    print(f"Student Name: {Students_Name}")
    print(f"Weekly Budget: P{Weekly_Budget:.2f}")
    print("=" * 60)
    
    if orders:
        print(f"{'#':<3} {'Category':<20} {'Description':<20} {'Amount':>10} {'Alert':<15}")
        print("-" * 60)
        for order in orders:
            alert_tag = "! High Alert!" if order["is_high_expense"] else ""
            print(f"{order['seq_num']:<3} {order['category_name']:<20} {order['description']:<20} P{order['amount']:>8.2f} {alert_tag:<15}")
    else:
        print("No expenses recorded.")
    
    print("=" * 70)
    print(f"Total Amount Spent:    P{total_spent:>8.2f}")
    print(f"Remaining Balance:     P{remaining_balance:>8.2f}")
    print(f"Budget Status:         {budget_status}")
    print("=" * 70)
    
    continue_choice = input("\nDo you want to enter another record? (yes/no): ").lower()
    if continue_choice != "yes" and continue_choice != "y":
        break

            