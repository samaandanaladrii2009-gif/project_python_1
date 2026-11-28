# كلمة import os هي أمر في لغة 
# بايثون يُستخدم لاستيراد مكتبة مدمجة تسمى os (اختصار لـ Operating System - نظام التشغيل).
import os
from the_data_bakerySAH import assigned_staff_name


def check_staff_and_show_report():
    print("\n" + "="*42)
    print("         🔐 STAFF AUTHORIZATION         ")
    print("="*42)
    
    choice = input(
        "Are you a store employee?\n"
        "  [1] Yes -> Open staff list & view management sales reports\n"
        "  [2] No  -> Return to main menu\n"
        "👉 Please enter your choice (1 or 2): "
    ).strip()
    
    if choice == "1":
        print("\n--- Select Your Staff Name ---")
        
        staff_list = [
            assigned_staff_name,   # الموظف الأساسي
            "Haifa Abdullah",         # موظف 2
            "Aya Basheer"         # موظف 3
        ]
        
        for index, staff_name in enumerate(staff_list, start=1):
            print(f"  [{index}] {staff_name}")
            
        staff_input = input("\n👉 Enter the staff option number (e.g., 1) or type your exact name: ").strip()
        
        selected_staff = ""
        if staff_input.isdigit():
            idx = int(staff_input) - 1
            if 0 <= idx < len(staff_list):
                selected_staff = staff_list[idx]
        else:
            for name in staff_list:
                if staff_input.lower() == name.lower():
                    selected_staff = name
                    break
        
        if selected_staff:
            print(f"\nWelcome, {selected_staff}!")
            confirm = input("👉 Are you sure you want to open the management sales report? (Type 'yes' to confirm): ").strip().lower()
            
            if confirm == "yes":
                print("\n🔐 Access Granted! Loading Management Report...\n")
                # 🚀 تشغيل التقرير هنا حصرياً
                def generate_sales_report():
                    print("\n" + "═" * 50)
                    print("       UMM AL-QURA BAKERY - MANAGEMENT REPORT       📊")
                    print("═" * 50)
                
                    # التحقق من وجود ملف السجلات
                    if not os.path.exists("orders_log.txt"):
                        print(" No sales records found yet! ('orders_log.txt' is missing).")
                        print("═" * 50)
                        return
                
                    total_revenue = 0.0
                    total_orders = 0
                    payment_methods_count = {"Cash": 0, "Credit Card": 0, "Mada": 0}
                    order_types_count = {"Pickup": 0, "Delivery": 0}
                    staff_sales = {}
                
                    # قراءة وتحليل ملف السجلات سطراً بسطر
                    with open("orders_log.txt", "r", encoding="utf-8") as file:
                        for line in file:
                            line = line.strip()
                            if not line:
                                continue
                            
                            total_orders += 1
                            parts = [p.strip() for p in line.split("|")]
                            
                            # استخراج البيانات من السطر المنظم
                            try:
                                # مثال على محتوى السطر:
                                # InvoiceID: 123456 | Date: 2026-11-15 21:00:00 | Customer: Sama | ... | Total: SR 125.50
                                for part in parts:
                                    if part.startswith("Total: SR"):
                                        # استخراج المبلغ المالي
                                        amount_str = part.replace("Total: SR", "").strip()
                                        total_revenue += float(amount_str)
                                    elif part.startswith("Payment:"):
                                        pay_method = part.replace("Payment:", "").strip()
                                        if pay_method in payment_methods_count:
                                            payment_methods_count[pay_method] += 1
                                    elif part.startswith("Type:"):
                                        o_type = part.replace("Type:", "").strip()
                                        if o_type in order_types_count:
                                            order_types_count[o_type] += 1
                                    elif part.startswith("Staff:"):
                                        staff_name = part.replace("Staff:", "").strip()
                                        staff_sales[staff_name] = staff_sales.get(staff_name, 0) + 1
                            except Exception as e:
                                # تجاهل أي سطر فيه خطأ تنسيق بسيط لضمان استمرار النظام
                                continue
                
                    # عرض التقرير التحليلي بشكل مرتب واحترافي
                    print(f" 📈 Total Orders Placed : {total_orders}")
                    print(f" 💰 Total Revenue       : SR {total_revenue:.2f}")
                    print("-" * 50)
                    
                    print(" 🛍️ Order Types Breakdown:")
                    for o_type, count in order_types_count.items():
                        print(f"   • {o_type:<10} : {count} orders")
                    
                    print("-" * 50)
                    print(" 💳 Payment Methods Usage:")
                    for method, count in payment_methods_count.items():
                        print(f"   • {method:<12} : {count} transactions")
                
                    print("-" * 50)
                    print(" 👩‍🍳 Staff Performance (Orders Handled):")
                    if staff_sales:
                        for staff, count in staff_sales.items():
                            print(f"   • {staff:<25} : {count} orders")
                    else:
                        print("   • No staff data recorded yet.")
                        
                    print("═" * 50)
                    print(" ✨ Report Generated Successfully (Grade: A+ Level) ✨")
                    print("═" * 50 + "\n")

                generate_sales_report()
            else:
                print("❌ Action cancelled. Report will not be opened. Returning to menu...")
        else:
            print("❌ Access Denied: The name or number you entered does not match our staff records.")
            
    elif choice == "2":
        print("🔒 Access restricted. Returning to main menu...")
        print()
        return False  # <--- مهم جداً عشان يعرف البرنامج إننا طلعنا وما نبي تقرير
    else:
        print("⚠️ Invalid choice! Please enter 1 or 2.")
    
    return 
    

if __name__ == "__main__":
    check_staff_and_show_report()
    
