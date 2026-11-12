
#print(f"     𝕎𝕖𝕝𝕔𝕠𝕞𝕖 {the_name} 𝕥𝕠 𝕠𝕦𝕣 𝕓𝕒𝕜𝕖𝕣𝕪⨟ 𝕤𝕚𝕥 𝕓𝕒𝕔𝕜 𝕒𝕟𝕕 𝕖𝕟𝕛𝕠𝕪 𝕤𝕠𝕞𝕖 𝕕𝕖𝕝𝕚𝕔𝕚𝕠𝕦𝕤 𝕓𝕒𝕜𝕖𝕕 𝕘𝕠𝕠𝕕𝕤.")
menu = {
    # 1. Drinks Menu
    "Drinks Menu": {
        "Espresso": 3.00,
        "Cappuccino": 4.50,
        "Iced Latte": 4.75,
        "Spanish Latte": 5.50,
        "Matcha Latte": 5.00,
        "Fresh Orange Juice": 4.00
    },

    # 2. Bakery & Sweets Menu
    "Bakery & Sweets Menu": {
        "Butter Croissant": 3.50,
        "Chocolate Muffin": 3.00,
        "Cinnamon Roll": 4.25,
        "Cheesecake Slice": 5.50,
        "Pistachio Tart": 4.75,
        "Chocolate Cookie": 2.50
    },

    # 3. Sandwiches & Breakfast Menu
    "Sandwiches & Breakfast Menu": {
        "Club Sandwich": 7.50,
        "Halloumi Panini": 6.50,
        "Egg & Cheese Toast": 5.00,
        "Avocado Toast": 7.00,
        "Pancake Stack": 6.50,
        "Shakshuka": 8.00
    }
}
print("""

            ░░░░░░░░░░░░░▐░░░░░█░░░█░░░▄░░░░░░░
            ░░░░░░░░░░░░░░█░░░░▐░░░█░░░█░░░░░░░
            ░░░░░░░░░░░░░░░░░░░▄▄▄░░░░░░░░░░░░░
            ░░░░░░░░░░░▄▄▀▀▀▀▀▀░░░▀▀▀▀▀▀█▄░░░░░
            ░░░░░░░░░▄█▀▀█░░░▄▄░░░░░░░▐░░░▀▄░░░
            ░░░░░░░░░█░░░░█░░░░░░░░░▀░░░░░░▐░░░
            ░░░░░░░░░█░░░░▐░░░░░█░░░░░▄░░░░░█░░
            ░░░░░░░░░██░░░▐░░░░░░░░░░░░░░░░░▐░░
            ░░▄█▀▀▀▀▀█░██░▐░░░░░░░░░░░░░░░░░░▌░
            ░░█░░░░░░░▀█░▀█▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄█░░
            ░░░▀▄▄▄▄▄▄▄▄█░░░░░░░░░░░░░░░░░░░░░░  

 """)
print("   .. ｡｡◦◦｡。◦ﾟ·🎀 ßαƙҽɾყ 𝓢𝓐𝓗  🎀 ·ﾟ◦｡｡◦◦｡。..   ")
print("─────❅──────────❅──────────❅──────────❅───── \n")

# الحلقة التكرارية المزدوجة الصحيحة
for category_name, items_dict in menu.items():
    print(f"📌 {category_name}:")
    print("-" * 35)
    
    for item_name, price in items_dict.items():
        #  و مسافه محدده التأكد من طباعة اسم الصنف والسعر الرقمي بشكل صحيح
        print("    ", f"{item_name:<25} : SR {price:>5.2f}")
        
    print()
print("─────❅──────────❅──────────❅──────────❅───── \n")



def the_user_order(menu_dict):
    # استخراج جميع أسماء الأغذية والمشروبات من المنيو المتداخل وتحويلها إلى أحرف صغيرة للمقارنة الدقيقة
    valid_items_lower = []
    for category in menu_dict.values():
        for item_name in category.keys():
            valid_items_lower.append(item_name.lower())

    # 1. استقبال أسماء الطلبات مفصولة بفاصلة
    raw_input = input("Enter all requests here, separated by commas: ").split(",")
    items = [item.strip().lower() for item in raw_input if item.strip()]

    # 2. التعامل مع السلة الفارغة
    if not items:
        re_order = input('The cart is empty. If you would like to place the order again, type "re-order": ').strip().lower()
        if re_order == "re-order":
            return the_user_order(menu_dict)
        else:
            print("No order was placed.")
            return {}

    # 3. التحقق من توفر جميع العناصر في المنيو وتعديلها إن لزم
    while True:
        invalid_items = [item for item in items if item not in valid_items_lower]

        if not invalid_items:
            print("\nExcellent! All your requests are on the menu.")
            break

        print(f"\nWe regret that these items {invalid_items} are not on the menu.")
        change_the_order = input('If you wish to change a request, type "yes"; to delete a request, type "delete"; to cancel all, type "delete requests": ').strip().lower()

        if change_the_order == "yes":
            old_item = input("Which item do you want to change? write its name: ").strip().lower()
            if old_item in items:
                new_item = input("Write your new request to replace the old one: ").strip().lower()
                index = items.index(old_item)
                items[index] = new_item
            else:
                print("That item is not in your current order list.")

        elif change_the_order == "delete":
            item_to_delete = input("Which request do you want to delete? ").strip().lower()
            if item_to_delete in items:
                items.remove(item_to_delete)
                print(f"Removed '{item_to_delete}' from your requests.")
            else:
                print("Item not found in your orders.")

        elif change_the_order == "delete requests":
            items.clear()
            print("All your requests have been canceled.")
            return {}
        else:
            print("Invalid choice! Please try again.")

    # 4. تحديد الكمية لكل عنصر
    the_order = {}
    print("\n--- Specify Quantities ---")
    
    unique_items = list(set(items)) 

    for item in unique_items:
        while True:
            try:
                quantity = int(input(f"How many '{item}' would you like to order? \n"))
                if quantity > 0:
                    the_order[item] = quantity
                    break
                else:
                    print("Please enter a number greater than 0.")
            except ValueError:
                print("Invalid input! Please enter a valid number.")

    # 5. عرض قائمة الطلبات النهائية مع الكميات بكامل العناصر
    print("\n=============================")
    print("Final Order Summary:")
    for item, qty in the_order.items():
        print(f"- {item}: {qty}")
    print("=============================")

    return the_order

# تشغيل الدالة
the_user_order(menu)

