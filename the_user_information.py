def data_for_ueser():
    # حلقة التحقق من الاسم: حروف ومسافات فقط (بدون أرقام أو رموز)
    while True:
        the_name = input("Please write your full name here (letters only): \n").strip()

        if the_name == "":
            print("Error: the name cannot be empty! Please try again.\n")
        elif not all(ch.isalpha() or ch == " " for ch in the_name):
            print("Error: the name must contain letters only (no numbers or symbols)! Please try again.\n")
        else:
            break

    #         2) ch.isalpha()
    # ترجع True لو الحرف حرف (عربي أو إنجليزي)، وترجع False لو رقم أو رمز.

    #     ) for ch in the_name
    # يمر على الاسم حرف حرف. ch هو الحرف اللي واقف عليه الحين (من كلمة character).
    # مثلًا لو الاسم sama، يفحص: s ثم a ثم m ثم a.
    
    # "a".isalpha() ترجع True
    # "5".isalpha() ترجع False
    # "!".isalpha() ترجع False
    
    # 3) or ch == " "
    # معناها: أو الحرف مسافة. بدونها Sama Ali ينرفض لأن المسافة ليست حرف.
    
    # 4) all(...)
    # ترجع True فقط لو كل الحروف اجتازت الشرط، ولو حرف واحد فشل ترجع False.
    
    # 1. حلقة التحقق من البريد الإلكتروني (الإدخال أصبح داخل الحلقة)
    while True:

        the_emil = input("Enter your email here, ensuring it ends with .com : \n")
        if the_emil.endswith("@gmail.com") or the_emil.endswith("@outlook.com") or the_emil.endswith("@hotmail.com") or the_emil.endswith("@yahoo.com") or the_emil.endswith("@icloud.com"):
            break  # الخروج من الحلقة إذا كان صحيحاً
        else:
            print("Sorry, the email address must end with .com. Please try again.\n") 
            
    the_location = input("Enter your location: \n")
    # 2. حلقة التحقق من رقم الهاتف (الإدخال أصبح داخل الحلقة لضمان التكرار عند الخطأ)
    while True:
        the_namber_phone = input("Enter a phone number here, ensuring it consists of 10 digits: \n").strip()

        if not (the_namber_phone.isascii() and the_namber_phone.isdigit()):
            print("Error: Please enter numbers only, without letters or symbols. Please try again.\n")
        elif len(the_namber_phone) < 10:
            print("Error: The number is too short. It must be exactly 10 digits. Please re-enter it.\n")
        elif len(the_namber_phone) > 10:
            print("Error: The number is too long. It must be exactly 10 digits. Please re-enter it.\n")
        else:
            break
    print("\n⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘")
    print(f" Name     : {the_name}")
    print(f" Email    : {the_emil}")
    print(f" Phone    : {the_namber_phone}")
    print(f" Location : {the_location}")
    print("⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘\n","\n")

    print(f""" 
     𝕎𝕖𝕝𝕔𝕠𝕞𝕖  {the_name } 𝕥𝕠 𝕠𝕦𝕣 𝕝𝕚𝕥𝕥𝕝𝕖 𝕓𝕒𝕜𝕖𝕣𝕪❕ ℂ𝕠𝕞𝕖 𝕒𝕟𝕕 𝕖𝕟𝕛𝕠𝕪 𝕠𝕦𝕣 𝕗𝕚𝕟𝕖𝕤𝕥 𝕠𝕗𝕗𝕖𝕣𝕚𝕟𝕘𝕤—𝕥𝕣𝕖𝕒𝕥 𝕪𝕠𝕦𝕣𝕤𝕖𝕝𝕗❕""")

  #ملف لحفظ جميع البيانات لاخر العلمات التسويقه و العمل بيها ك تقرير 
    with open("the_user_data.txt", "a", encoding="utf-8") as f:
    
        f.write(f"\n{the_name}\n")
        f.write(f"{the_emil}\n")
        f.write(f"{the_namber_phone}\n")
        f.write(f"{the_location}\n")
        f.write("========================================\n")

 # ملف موقت لاخر علميت طلب و يتم استعملها في استعدء البيانات و طباعتها في الفاتوره 
    with open("the_user_w_data.txt", "w", encoding="utf-8") as f:
        
            f.write(f"\n{the_name}\n")
            f.write(f"{the_emil}\n")
            f.write(f"{the_namber_phone}\n")
            f.write(f"{the_location}\n")
            f.write("========================================\n")
   
    print("")
