"""
BAKERY SAH - واجهة رسومية بمكتبة Turtle
الألوان: أبيض / بني / بيج
التشغيل:  python bakery_turtle.py
(ضعي الملف بنفس مجلد the_data_bakerySAH.py)
"""
import random
import turtle
from datetime import datetime

from the_data_bakerySAH import (
    bakery_name, bakery_slogan, bakery_branch, bakery_phone,
    staff_members, assigned_staff_name, staff_role, staff_id,
)

# ---------------------------------------------------------------- الألوان
DARK = "#3E2723"
BROWN = "#6D4C41"
CARAMEL = "#A1887F"
BEIGE = "#EFDFC8"
CREAM = "#FAF3E8"
WHITE = "#FFFFFF"
RED = "#B71C1C"

# ---------------------------------------------------------------- البيانات
MENU = {
    "Drinks": {
        "Espresso": 3.00, "Cappuccino": 4.50, "Iced Latte": 4.75,
        "Spanish Latte": 5.50, "Matcha Latte": 5.00, "Fresh Orange Juice": 4.00,
    },
    "Bakery & Sweets": {
        "Butter Croissant": 3.50, "Chocolate Muffin": 3.00, "Cinnamon Roll": 4.25,
        "Cheesecake Slice": 5.50, "Pistachio Tart": 4.75, "Chocolate Cookie": 2.50,
    },
    "Sandwiches": {
        "Club Sandwich": 7.50, "Halloumi Panini": 6.50, "Egg & Cheese Toast": 5.00,
        "Avocado Toast": 7.00, "Pancake Stack": 6.50, "Shakshuka": 8.00,
    },
}
PRICES = {n.lower(): p for cat in MENU.values() for n, p in cat.items()}
EMAIL_DOMAINS = ("@gmail.com", "@outlook.com", "@hotmail.com", "@yahoo.com", "@icloud.com")
LOG_FILE = "orders_log.txt"

state = {
    "customer": {}, "cart": {}, "cat": "Drinks", "type": "Pickup",
    "payment": "Cash", "address": "", "msg": "", "invoice": None, "rating": 0,
}

# ---------------------------------------------------------------- إعداد النافذة
screen = turtle.Screen()
screen.setup(900, 700)
screen.title(f"{bakery_name}")
screen.bgcolor(CREAM)
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.speed(0)

buttons = []  # كل زر: (x1, y1, x2, y2, function)


# ---------------------------------------------------------------- أدوات الرسم
def rect(x1, y1, x2, y2, fill, line=None):
    pen.goto(x1, y1)
    pen.color(line or fill, fill)
    pen.pensize(2)
    pen.pendown()
    pen.begin_fill()
    for p in ((x2, y1), (x2, y2), (x1, y2), (x1, y1)):
        pen.goto(*p)
    pen.end_fill()
    pen.penup()


def text(x, y, s, size=14, color=DARK, bold=False, align="center"):
    pen.goto(x, y)
    pen.color(color)
    pen.write(s, align=align, font=("Arial", size, "bold" if bold else "normal"))


def card(x1, y1, x2, y2, fill=WHITE):
    rect(x1, y1, x2, y2, fill, line=BEIGE)


def button(x1, y1, x2, y2, label, func, fill=BROWN, fg=WHITE, size=14):
    rect(x1, y1, x2, y2, fill)
    text((x1 + x2) / 2, (y1 + y2) / 2 - size * 0.7, label, size, fg, bold=True)
    buttons.append((x1, y1, x2, y2, func))


def header(subtitle=None):
    rect(-450, 250, 450, 350, DARK)
    text(0, 285, bakery_name, 32, BEIGE, bold=True)
    text(0, 258, subtitle or bakery_slogan, 12, CARAMEL)


def begin():
    pen.clear()
    buttons.clear()
    header_done = False  # noqa: F841


def done():
    screen.update()


def on_click(x, y):
    for x1, y1, x2, y2, func in reversed(buttons):
        if x1 <= x <= x2 and y1 <= y <= y2:
            func()
            break


def calc_totals(delivery):
    subtotal = sum(PRICES[i] * q for i, q in state["cart"].items())
    discount = subtotal * 0.05 if subtotal > 100 else 0
    fee = 10 if delivery else 0
    return subtotal, discount, fee, subtotal - discount + fee


def ask(title, prompt, check=None, error=""):
    """نافذة إدخال نص. ترجع None لو ضغطتِ Cancel."""
    msg = prompt
    while True:
        val = screen.textinput(title, msg)
        if val is None:
            return None
        val = val.strip()
        if check is None or check(val):
            return val
        msg = f"{error}\n\n{prompt}"


# =========================================================== 1) التسجيل / الترحيب
def screen_welcome():
    begin()
    header()
    card(-350, -60, 350, 200)
    text(0, 150, "Welcome!", 26, DARK, bold=True)
    text(0, 105, bakery_branch, 13, BROWN)
    text(0, 75, bakery_phone, 13, BROWN)
    text(0, 20, "Register your details to start your order", 13, CARAMEL)
    button(-200, -150, 200, -90, "Start ordering", register, size=18)
    button(-200, -230, 200, -170, "Staff login", screen_staff, fill=BEIGE, fg=DARK, size=16)
    done()


def register():
    name = ask("Registration", "Please write your full name:",
               lambda v: v != "", "Name cannot be empty.")
    if name is None:
        return
    email = ask("Registration", "Enter your email (gmail / outlook / hotmail / yahoo / icloud):",
                lambda v: v.lower().endswith(EMAIL_DOMAINS),
                "Sorry, the email must end with a valid domain such as @gmail.com")
    if email is None:
        return
    loc = ask("Registration", "Enter your location:", lambda v: v != "", "Location cannot be empty.")
    if loc is None:
        return
    phone = ask("Registration", "Enter a phone number (10 digits):",
                lambda v: v.isdigit() and len(v) == 10,
                "Error: the phone number must be exactly 10 digits!")
    if phone is None:
        return

    state["customer"] = {"name": name, "email": email, "phone": phone, "loc": loc}
    block = f"\n{name}\n{email}\n{phone}\n{loc}\n{'=' * 40}\n"
    with open("the_user_data.txt", "a", encoding="utf-8") as f:
        f.write(block)
    with open("the_user_w_data.txt", "w", encoding="utf-8") as f:
        f.write(block)
    screen_menu()


# =========================================================== 2) المنيو
def screen_menu():
    begin()
    cart = state["cart"]
    header(f"Hello {state['customer'].get('name', '')}  |  {bakery_slogan}")

    # تبويبات الأقسام
    for i, c in enumerate(MENU):
        x1 = -410 + i * 280
        active = c == state["cat"]
        button(x1, 175, x1 + 270, 225, c, lambda c=c: set_cat(c),
               fill=BROWN if active else BEIGE, fg=WHITE if active else DARK, size=14)

    # بطاقات الأصناف (عمودين × ثلاثة صفوف)
    for idx, (name, price) in enumerate(MENU[state["cat"]].items()):
        col, row = idx % 2, idx // 2
        x1 = -420 + col * 430
        x2 = x1 + 410
        y2 = 150 - row * 100
        y1 = y2 - 90
        key = name.lower()
        card(x1, y1, x2, y2)
        text(x1 + 15, y1 + 50, name, 14, DARK, bold=True, align="left")
        text(x1 + 15, y1 + 22, f"SR {price:.2f}", 12, BROWN, align="left")
        button(x2 - 150, y1 + 25, x2 - 110, y1 + 65, "-", lambda k=key: change(k, -1),
               fill=BEIGE, fg=DARK, size=16)
        text(x2 - 80, y1 + 33, str(cart.get(key, 0)), 16, DARK, bold=True)
        button(x2 - 50, y1 + 25, x2 - 10, y1 + 65, "+", lambda k=key: change(k, 1),
               fill=BEIGE, fg=DARK, size=16)

    # شريط السلة
    n = sum(cart.values())
    total = sum(PRICES[i] * q for i, q in cart.items())
    rect(-420, -260, 420, -180, DARK)
    text(-400, -232, f"Cart: {n} items   |   SR {total:.2f}", 16, WHITE, bold=True, align="left")
    button(220, -250, 410, -190, "Checkout", go_checkout, fill=BEIGE, fg=DARK, size=15)
    if state["msg"]:
        text(0, -300, state["msg"], 13, RED, bold=True)
    done()


def set_cat(c):
    state["cat"] = c
    state["msg"] = ""
    screen_menu()


def change(key, d):
    cart = state["cart"]
    new = max(0, cart.get(key, 0) + d)
    if new:
        cart[key] = new
    else:
        cart.pop(key, None)
    state["msg"] = ""
    screen_menu()


def go_checkout():
    if not state["cart"]:
        state["msg"] = "Your cart is empty! Add something first."
        screen_menu()
    else:
        state["msg"] = ""
        screen_checkout()


# =========================================================== 3) الدفع
def screen_checkout():
    begin()
    header("Checkout")
    delivery = state["type"] == "Delivery"
    subtotal, discount, fee, total = calc_totals(delivery)

    # ملخص الطلب
    card(-420, -300, -10, 225)
    items = list(state["cart"].items())
    for i, (name, q) in enumerate(items[:7]):
        y = 190 - i * 26
        text(-400, y, f"{q} x {name.title()}", 13, DARK, align="left")
        text(-30, y, f"SR {PRICES[name] * q:.2f}", 13, BROWN, align="right")
    if len(items) > 7:
        text(-400, 190 - 7 * 26, f"+ {len(items) - 7} more items...", 12, CARAMEL, align="left")
    for label, val, y, b in (("Subtotal", subtotal, -130, False), ("Discount (5%)", -discount, -160, False),
                             ("Delivery fee", fee, -190, False), ("TOTAL", total, -245, True)):
        text(-400, y, label, 16 if b else 13, DARK, bold=b, align="left")
        text(-30, y, f"SR {val:.2f}", 16 if b else 13, DARK, bold=b, align="right")

    # نوع الطلب
    text(30, 195, "Order type", 14, DARK, bold=True, align="left")
    for i, v in enumerate(("Pickup", "Delivery")):
        x1 = 30 + i * 195
        on = state["type"] == v
        button(x1, 140, x1 + 185, 185, v, lambda v=v: set_opt("type", v),
               fill=BROWN if on else BEIGE, fg=WHITE if on else DARK)

    # طريقة الدفع
    text(30, 100, "Payment method", 14, DARK, bold=True, align="left")
    for i, v in enumerate(("Cash", "Credit Card", "Mada")):
        x1 = 30 + i * 130
        on = state["payment"] == v
        button(x1, 45, x1 + 120, 90, v, lambda v=v: set_opt("payment", v),
               fill=BROWN if on else BEIGE, fg=WHITE if on else DARK, size=12)

    # العنوان
    if delivery:
        addr = state["address"] or "(not set)"
        text(30, 5, f"Address: {addr[:34]}", 12, BROWN, align="left")
        button(30, -50, 380, -5, "Enter / change address", set_address, fill=BEIGE, fg=DARK, size=12)

    if state["msg"]:
        text(205, -95, state["msg"], 12, RED, bold=True)
    button(30, -200, 380, -140, "Confirm order", confirm_order, size=16)
    button(30, -280, 380, -225, "Back to menu", screen_menu, fill=BEIGE, fg=DARK, size=14)
    done()


def set_opt(key, v):
    state[key] = v
    state["msg"] = ""
    screen_checkout()


def set_address():
    a = ask("Delivery", "Enter your delivery address:", lambda v: v != "", "Address cannot be empty.")
    if a:
        state["address"] = a
        state["msg"] = ""
    screen_checkout()


def confirm_order():
    if state["type"] == "Delivery" and not state["address"]:
        state["msg"] = "Please enter your delivery address."
        screen_checkout()
        return
    finalize_order()
    screen_invoice()


# =========================================================== 4) الفاتورة
def finalize_order():
    """تحفظ الطلب في orders_log.txt مرة واحدة (نفس صيغة project.py)."""
    delivery = state["type"] == "Delivery"
    subtotal, discount, fee, total = calc_totals(delivery)
    now = datetime.now()
    inv = {
        "id": random.randint(100000, 999999),
        "date": now.strftime("%Y-%m-%d"), "time": now.strftime("%H:%M:%S"),
        "cart": dict(state["cart"]), "type": state["type"], "payment": state["payment"],
        "address": state["address"] if delivery else "Pickup from Bakery",
        "subtotal": subtotal, "discount": discount, "fee": fee, "total": total,
    }
    c = state["customer"]
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"InvoiceID: {inv['id']} | Date: {inv['date']} {inv['time']} | "
                f"Customer: {c.get('name', 'Guest')} | Staff: {assigned_staff_name} | "
                f"Type: {inv['type']} | Payment: {inv['payment']} | "
                f"Items: {inv['cart']} | Total: SR {inv['total']:.2f}\n")
    state["invoice"] = inv
    state["rating"] = 0


def screen_invoice():
    begin()
    header("FINAL INVOICE")
    inv = state["invoice"]
    c = state["customer"]

    card(-430, -250, -10, 230)
    items = list(inv["cart"].items())
    for i, (name, q) in enumerate(items[:8]):
        y = 195 - i * 24
        text(-410, y, f"{q} x {name.title()}", 13, DARK, align="left")
        text(-30, y, f"SR {PRICES[name] * q:.2f}", 13, BROWN, align="right")
    if len(items) > 8:
        text(-410, 195 - 8 * 24, f"+ {len(items) - 8} more items...", 12, CARAMEL, align="left")
    for label, val, y, b in (("Subtotal", inv["subtotal"], -60, False),
                             ("Discount (5%)", -inv["discount"], -90, False),
                             ("Delivery fee", inv["fee"], -120, False),
                             ("TOTAL", inv["total"], -175, True)):
        text(-410, y, label, 17 if b else 13, DARK, bold=b, align="left")
        text(-30, y, f"SR {val:.2f}", 17 if b else 13, DARK, bold=b, align="right")

    card(10, -80, 430, 230)
    rows = [("Invoice #", inv["id"]), ("Date", f"{inv['date']} {inv['time']}"),
            ("Order type", inv["type"]), ("Address", str(inv["address"])[:26]),
            ("Payment", inv["payment"]), ("Staff", assigned_staff_name),
            ("Role", staff_role), ("Customer", c.get("name", "")),
            ("Phone", c.get("phone", "")), ("Email", c.get("email", "")[:26])]
    for i, (a, b) in enumerate(rows):
        y = 198 - i * 27
        text(25, y, a, 12, BROWN, align="left")
        text(415, y, str(b), 12, DARK, align="right")

    text(220, -110, "Rate your experience", 14, DARK, bold=True)
    for n in range(1, 6):
        x1 = 10 + (n - 1) * 85
        on = n <= state["rating"]
        button(x1, -180, x1 + 75, -130, f"{n} *", lambda n=n: rate(n),
               fill=BROWN if on else BEIGE, fg=WHITE if on else DARK)
    if state["rating"]:
        text(220, -215, f"Thank you for your feedback!  ({state['rating']}/5)", 12, BROWN)
    else:
        text(220, -215, "Thank you for choosing us! Enjoy your treats", 12, CARAMEL)

    button(-430, -320, -10, -265, "New order", new_order, size=15)
    button(10, -320, 430, -265, "Staff login", screen_staff, fill=BEIGE, fg=DARK, size=15)
    done()


def rate(n):
    state["rating"] = n
    screen_invoice()


def new_order():
    state["cart"] = {}
    state["type"], state["payment"], state["address"] = "Pickup", "Cash", ""
    state["msg"] = ""
    screen_menu()


# =========================================================== 5) دخول الموظفين
def screen_staff():
    begin()
    header("Staff authorization")
    text(0, 190, "Are you a store employee? Select your name:", 15, DARK, bold=True)
    for i, (name, info) in enumerate(staff_members.items()):
        y2 = 150 - i * 75
        button(-250, y2 - 60, 250, y2, f"{name}  -  {info[0]}",
               lambda n=name: screen_confirm(n), fill=BEIGE, fg=DARK, size=15)
    button(-250, -240, 250, -180, "Back (I'm a customer)", screen_welcome, size=15)
    done()


def screen_confirm(name):
    begin()
    header("Staff authorization")
    card(-300, -40, 300, 170)
    text(0, 105, f"Welcome, {name}!", 22, DARK, bold=True)
    text(0, 55, "Open the management sales report?", 14, BROWN)
    button(-290, -150, -10, -90, "Yes, open report", lambda: screen_report(name), size=15)
    button(10, -150, 290, -90, "Cancel", screen_staff, fill=BEIGE, fg=DARK, size=15)
    done()


# =========================================================== 6) تقرير الإدارة
def read_report():
    import os
    if not os.path.exists(LOG_FILE):
        return None
    r = {"orders": 0, "revenue": 0.0, "types": {"Pickup": 0, "Delivery": 0},
         "pay": {"Cash": 0, "Credit Card": 0, "Mada": 0}, "staff": {}}
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            r["orders"] += 1
            for part in (p.strip() for p in line.split("|")):
                try:
                    if part.startswith("Total: SR"):
                        r["revenue"] += float(part.replace("Total: SR", "").strip())
                    elif part.startswith("Payment:"):
                        k = part.replace("Payment:", "").strip()
                        if k in r["pay"]:
                            r["pay"][k] += 1
                    elif part.startswith("Type:"):
                        k = part.replace("Type:", "").strip()
                        if k in r["types"]:
                            r["types"][k] += 1
                    elif part.startswith("Staff:"):
                        k = part.replace("Staff:", "").strip()
                        r["staff"][k] = r["staff"].get(k, 0) + 1
                except ValueError:
                    continue
    return r


def screen_report(name):
    begin()
    header("UMM AL-QURA BAKERY - Management Report")
    r = read_report()
    if r is None:
        card(-300, -40, 300, 150)
        text(0, 60, "No sales records found yet!", 16, DARK, bold=True)
        text(0, 30, "('orders_log.txt' is missing)", 12, BROWN)
    else:
        card(-430, 90, -10, 215, BEIGE)
        text(-220, 175, "Total orders", 13, BROWN)
        text(-220, 125, str(r["orders"]), 28, DARK, bold=True)
        card(10, 90, 430, 215, BEIGE)
        text(220, 175, "Total revenue", 13, BROWN)
        text(220, 125, f"SR {r['revenue']:.2f}", 28, DARK, bold=True)

        card(-430, -245, -10, 70)
        lines = [("Order types", None)] + list(r["types"].items()) + \
                [("Payment methods", None)] + list(r["pay"].items())
        for i, (k, v) in enumerate(lines):
            y = 38 - i * 36
            if v is None:
                text(-410, y, k, 14, DARK, bold=True, align="left")
            else:
                text(-395, y, k, 13, BROWN, align="left")
                text(-30, y, str(v), 13, DARK, align="right")

        card(10, -245, 430, 70)
        text(25, 40, "Staff performance (orders)", 14, DARK, bold=True, align="left")
        mx = max(r["staff"].values(), default=1)
        for i, (k, v) in enumerate(r["staff"].items()):
            y = 0 - i * 50
            text(25, y, k, 12, BROWN, align="left")
            rect(150, y - 2, 150 + 200 * v / mx, y + 18, BROWN)
            text(415, y, str(v), 13, DARK, bold=True, align="right")
        if not r["staff"]:
            text(220, 0, "No staff data recorded yet.", 12, CARAMEL)

    text(0, -285, f"Viewing as: {name}", 11, CARAMEL)
    button(-200, -335, 200, -295, "Back to start", screen_welcome, size=13)
    done()


# ---------------------------------------------------------------- التشغيل
screen.onscreenclick(on_click)
screen_welcome()
screen.mainloop()
