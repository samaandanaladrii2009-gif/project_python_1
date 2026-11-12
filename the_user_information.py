
the_name = input("Please write your full name here: \n")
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
print("⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘⫘\n","\n")

with open("the_user_data.txt", "a", encoding="utf-8") as f:

    f.write(f"{the_name}\n")
    f.write(f"{the_emil}\n")
    f.write(f"{the_namber_phone}\n")
    f.write(f"{the_location}\n")
    f.write("========================================")
    

print("")
