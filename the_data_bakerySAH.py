import random
bakery_name = "BAKERY SAH"
bakery_slogan = "Come and enjoy our finest offerings — treat yourself!"
bakery_branch = "Makkah - Al-Zahir, Umm Al-Qura University"
bakery_phone = "+966 5499845768"

# قائمة الموظفين عشان النظام يختار واحد منهم بشكل عشوائي مع كل طلب
staff_members ={
    "sama adnan":("The Baker",1346780123),
    "Haifa Abdullah":("the boss",2468098765),
    "Aya Basheer":("Accounting Manager",12309876556)
}
# 1. اختيار اسم موظف عشوائياً من مفاتيح القاموس
assigned_staff_name = random.choice(list(staff_members.keys()))

# 2. استخراج المسمى الوظيفي والرقم الوظيفي الخاص به من القاموس
staff_role, staff_id = staff_members[assigned_staff_name]
 
