from the_user_information import*
import random
from reports import  check_staff_and_show_report
from datetime import datetime
from the_data_bakerySAH import*

def run_order():
    # كل عملية الطلب داخل هذي الدالة، فنقدر نعيد تشغيلها بدون ما نعيد التسجيل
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
            change_the_order = input("\nSome items are not on the menu. What would you like to do?\n"
    "  1. 'yes'             -> Change an item\n"
    "  2. 'delete'          -> Delete an item\n"
    "  3. 'delete requests' -> Cancel all requests\n"
    "Enter your choice: ").strip().lower()
    
            if change_the_order == "yes" or change_the_order=="1":
                old_item = input("Which item do you want to change? write its name: ").strip().lower()
                if old_item in items:
                    new_item = input("Write your new request to replace the old one: ").strip().lower()
                    index = items.index(old_item)
                    items[index] = new_item
                else:
                    print("That item is not in your current order list.")
    
            elif change_the_order == "delete" or change_the_order=="2":
                item_to_delete = input("Which request do you want to delete? ").strip().lower()
                if item_to_delete in items:
                    items.remove(item_to_delete)
                    print(f"Removed '{item_to_delete}' from your requests.")
                else:
                    print("Item not found in your orders.")
    
            elif change_the_order == "delete requests" or change_the_order=="3":
                items.clear()
                print("All your requests have been canceled.")
                return {}
            else:
                print("Invalid choice! Please try again.")
    
        # 4. تحديد الكمية الأولية لكل عنصر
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
    
        # 5. حلقة التأكيد النهائية (تعديل، حذف، أو تأكيد)
        while the_order:
            print("\n=============================")
            print("Current Order Summary:")
            for item, qty in the_order.items():
                print(f"- {item}: {qty}")
            print("=============================")
    
            cancel_choice = input("\nDo you want to modify your order?\n"
    "  1. 'cancel'     -> Remove an item\n"
    "  2. 'change qty' -> Update quantity\n"
    "  3. 'cancel all' -> Cancel the whole order\n"
    "  4. 'confirm'    -> Finish and confirm order\n"
    "Enter your choice (1-4 or option name): ").strip().lower()
    
            # أ) حذف صنف محدد بالكامل
            if cancel_choice == "cancel" or cancel_choice=="1":
                print("\n--- REMOVE ITEM ---")
                item_to_cancel = input("Item name to remove: ").strip().lower()
                if item_to_cancel in the_order:
                    del the_order[item_to_cancel]
                    print(f"'{item_to_cancel}' has been removed from your order.")
                else:
                    print("Item not found in your order.")
    
            # ب) تعديل الكميات (يمر على كل عنصر في الطلبية ويسألك عنه)
            elif cancel_choice == "change qty" or cancel_choice=="2":
                print("\n--- CHANGE QUANTITY ---")
                for item, current_qty in list(the_order.items()):
                    while True:
                        new_qty_input = input(f"Enter new quantity for '{item}' (current: {current_qty}) [or press Enter to keep]: ").strip()
                        
                        # إذا ضغط Enter بدون كتابة شيء، تبقى الكمية كما هي
                        if new_qty_input == "":
                            break
                            
                        try:
                            new_qty = int(new_qty_input)
                            if new_qty > 0:
                                the_order[item] = new_qty
                                print(f" Updated '{item}' to {new_qty}.")
                                break
                            elif new_qty == 0:
                                del the_order[item]
                                print(f" Removed '{item}' from order.")
                                break
                            else:
                                print(" Quantity cannot be negative. Try again.")
                        except ValueError:
                            print(" Invalid input! Please enter a valid number.")
    
            # جـ) مسح القاموس بالكامل وإلغاء الطلب
            elif cancel_choice == "cancel all" or cancel_choice=="3":
                the_order.clear()
                print("All orders cancelled.")
                return {}
    
            # د) التأكيد النهائي والخروج من الدالة
            elif cancel_choice == "confirm" or cancel_choice=="4":
                print("\nOrder confirmed successfully!")
                break
            else:
                print("Invalid choice! Please try again.")
    
        return the_order

    # تشغيل الدالة
    the_order = the_user_order(menu)
    if the_order:
        # Calculate subtotal
        subtotal = 0
        for category in menu.values():
            for item_name, price in category.items():
                if item_name.lower() in the_order:
                    quantity = the_order[item_name.lower()]
                    subtotal += price * quantity
    
        # 2. Apply 5% discount when subtotal is more than SR 100
        if subtotal > 100:
            discount = subtotal * 0.05
        else:
            discount = 0
        discounted_total = subtotal - discount
        
        print("\n===== Choose Order Type =====")
        print("1. Pickup (Free)")
        print("2. Delivery (SR 10)")
        while True:
            choice = input(" Choose (1 or 2): ").strip()
    
            if choice == "1":
                order_type = "Pickup"
                address = "Pickup from Bakery"
                delivery_fee = 0
                break
    
            elif choice == "2":
                order_type = "Delivery"
                address = input("Enter your delivery address: ").strip()
                delivery_fee = 10
                break
    
            else:
                print("Invalid choice! Please enter 1 for Pickup or 2 for Delivery.")
    
        while True:
                payment_choice = input("Choose Payment Method (1 for Cash, 2 for Credit Card, 3 for Mada): ").strip()
        
                if payment_choice == "1":
                    payment_method = "Cash"
                    break
                elif payment_choice == "2":
                    payment_method = "Credit Card"
                    break
                elif payment_choice == "3":
                    payment_method = "Mada"
                    break
                else:
                    print("Invalid choice! Please choose 1, 2, or 3.")
        
        final_total = discounted_total + delivery_fee
        invoice_id = random.randint(100000, 999999)
        # استخراج التاريخ والوقت تلقائياً
        now = datetime.now()
        current_date = datetime.now().strftime("%Y-%m-%d")
        current_time = datetime.now().strftime("%H:%M:%S")
        # قراءة أول سطر (اسم المستخدم) من الملف النصي بسلامة تامة
        try:
           with open("the_user_w_data.txt", "r", encoding="utf-8") as f:
            the_name = f.readline().strip()
    
        except FileNotFoundError:
            the_name = "Guest" # قيمة احتياطية لو الملف مو موجود
    
        log_record = (
            f"InvoiceID: {invoice_id} | "
            f"Date: {current_date} {current_time} | "
            f"Customer: {the_name} | "
            f"Staff: {assigned_staff_name} | "
            f"Type: {order_type} | "
            f"Payment: {payment_method} | "
            f"Items: {the_order} | "
            f"Total: SR {final_total:.2f}\n"
        )
    
        # 6. حفظ السجل المحدث في الملف بدون مسح القديم (Append)
        with open("orders_log.txt", "a", encoding="utf-8") as log_file:
            log_file.write(log_record)
        print("\n")
    
        try:
             with open("the_user_w_data.txt", "r", encoding="utf-8") as f:
              f.readline().strip()
              the_name = f.readline().strip()
              the_emil = f.readline().strip()
              the_namber_phone = f.readline().strip()
              the_location = f.readline().strip()
            
        except FileNotFoundError:
               the_name = "Guest" # قيمة احتياطية لو الملف مو موجود
               the_emil = "N/A"
               the_namber_phone = "N/A"
               the_location = "N/A"
    
    
        print("════════════════════════════════════════════════════")
        print(" .. ｡｡◦◦｡。◦ﾟ·🎀 ßαƙҽɾყ 𝓢𝓐𝓗  🎀 ·ﾟ◦｡｡◦◦｡。..")
        print("              FINAL INVOICE")
        print("════════════════════════════════════\n")
        print("\n---------------------------------------------------")
        print(f"Subtotal:          SR {subtotal:.2f}")
        print(f"Discount (5%):    -SR {discount:.2f}")
        print(f"Delivery Fee:      SR {delivery_fee:.2f}")
        print("------------------------------------")
        print(f"FINAL TOTAL:       SR {final_total:.2f}")
        print("---------------------------------------------------")
        print(f"Order Type: {order_type}")
        print(f"Address location: {address}")
        print(f"Payment Method: {payment_method}")
        print(f"Invoice identification number:{invoice_id}")
        print(f"Date & Time: {current_date} at {current_time}")
        print(f"   • Name  : {assigned_staff_name}")
        print(f"   • Role  : {staff_role}")
        print(f"   • ID    : {staff_id}")
        print(" 👤 Customer Details:")
        print(f"   • Name    : {the_name}")
        print(f"   • Email   : {the_emil}")
        print(f"   • Phone   : {the_namber_phone}")
        print(f"   • Address : {the_location}")
        print("════════════════════════════════════════════════════")
        print("       Thank you for choosing us!")
        print("          Enjoy your treats! 🎀")
        print("\n===== Customer Feedback =====")
        
        while True:
            
            try:
                rating = int(input("Rate your experience (1-5 stars): "))
    
                if 1 <= rating <= 5:
                    print("Thank you for your feedback! 🎀")
                    print(f"Your rating: {rating}/5")
                    break
                else:
                    print("Please enter a number between 1 and 5.")
    
            except ValueError:
                print("Invalid input! Please enter a number.")
 
    else:
        print("\nThank you for trying our humble bakery; we hope you will visit us again and order from our delicious menu next time.")
        while True:
                try:
                    rating = int(input("Rate your experience (1-5 stars): "))
        
                    if 1 <= rating <= 5:
                        print("Thank you for your feedback! 🎀")
                        print(f"Your rating: {rating}/5")
                        break
                    else:
                        print("Please enter a number between 1 and 5.")
        
                except ValueError:
                    print("Invalid input! Please enter a number.")


# ===================== التشغيل الرئيسي =====================
# 1) تسجيل بيانات المستخدم مرة واحدة فقط (وتنحفظ كما هي)
try:
    data_for_ueser()
except KeyboardInterrupt:
    print("\n\n Registration interrupted. Goodbye! 👋")
    raise SystemExit

# 2) عملية الطلب تنعاد مع أي خطأ أو ضغطة Ctrl+C، بدون ما نطلب البيانات من جديد
failures = 0  # عدّاد الأخطاء المتتالية، عشان ما ندخل في دوران لا نهائي لو الخطأ يتكرر دايمًا
while True:
    try:
        run_order()
        failures = 0
        again = input("\nWould you like to place another order? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nYou have exited the program successfully. Thank you for visiting Bakery SAH! 👋")
            break
    except KeyboardInterrupt:
        print("\n\n⚠️ Ctrl+C was pressed - no problem! Your data is saved. Restarting your order... 🔄\n")
    except EOFError:
        print("\n\n Input stream ended unexpectedly. Exiting safely... 👋")
        raise SystemExit
    except Exception as e:
        failures += 1
        print(f"\n⚠️ An unexpected error occurred: {e}")
        if failures >= 3:
            print("The same problem keeps happening, so the program will stop now. Please restart it. 👋")
            break
        print("Your data is saved. Restarting your order... 🔄\n")

# 3) تقرير الموظفين مرة وحدة في النهاية
try:
    check_staff_and_show_report()
except KeyboardInterrupt:
    print("\n\n Goodbye! 👋")