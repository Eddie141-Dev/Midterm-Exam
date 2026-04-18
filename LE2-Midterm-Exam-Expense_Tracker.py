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
    ===============================================
    ============= Expenses Categories =============
    ===============================================
          """)
    print("#  Category           Example")
    for Expenses_Categories in Expenses_Categories:
        print(f"{Expenses_Categories[0]:<2} {Expenses_Categories[1]:<14} P{Expenses_Categories[2]:>3}")