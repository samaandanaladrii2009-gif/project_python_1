def deta_user():
    the_name = input("Please write your full name here: \n")
    # 1. حلقة التحقق من البريد الإلكتروني (الإدخال أصبح داخل الحلقة)
    while True:
        the_emil = input("Enter your email here, ensuring it ends with .com : \n")
        if the_emil.endswith(".com"):
            break  # الخروج من الحلقة إذا كان صحيحاً
        else:
            print("Sorry, the email address must end with .com. Please try again.\n") 
    the_location = input("Enter your location: \n")
    # 2. حلقة التحقق من رقم الهاتف (الإدخال أصبح داخل الحلقة لضمان التكرار عند الخطأ)
    while True:
        the_namber_phone = input("Enter a phone number here, ensuring it consists of 10 digits: \n")
        
        # استخدام str() لضمان عمل دالة الطول بدون أخطاء
        if len(str(the_namber_phone)) != 10:
            print("Error: The phone number must consist of exactly 10 digits! Please try again.\n")
        else:
            break  # الخروج من الحلقة إذا كان رقم الهاتف 10 أرقام تماماً

    # 3. طباعة جميع البيانات المدخلة بعد التأكد من صحتها
    print("\n⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘")
    print(f" Name     : {the_name}")
    print(f" Email    : {the_emil}")
    print(f" Phone    : {the_namber_phone}")
    print(f" Location : {the_location}")
    print("⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘\n")
    print(f"      𝕎𝕖𝕝𝕔𝕠𝕞𝕖 {the_name} 𝕥𝕠 𝕠𝕦𝕣 𝕓𝕒𝕜𝕖𝕣𝕪⨟ 𝕤𝕚𝕥 𝕓𝕒𝕔𝕜 𝕒𝕟𝕕 𝕖𝕟𝕛𝕠𝕪 𝕤𝕠𝕞𝕖 𝕕𝕖𝕝𝕚𝕔𝕚𝕠𝕦𝕤 𝕓𝕒𝕜𝕖𝕕 𝕘𝕠𝕠𝕕𝕤.")

# استدعاء الدالة لتشغيل البرنامج
deta_user()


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






