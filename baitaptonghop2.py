# ====== DATA BAN ĐẦU ======
saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyen Van An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Tran Thi Binh",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]


# ====== TÌM SỔ ======
def find_account(account_id):
    for acc in saving_accounts:
        if acc["account_id"] == account_id:
            return acc
    return None


# ====== HIỂN THỊ ======
def show_accounts():
    if len(saving_accounts) == 0:
        print("Danh sach so tiet kiem hien dang trong")
        return

    print("\nDanh sach so tiet kiem:")
    for i, acc in enumerate(saving_accounts, 1):
        print(f"{i}. Ma so: {acc['account_id']} | Khach hang: {acc['customer_name']} | "
              f"So tien: {acc['balance']} | Ky han: {acc['term_months']} thang | "
              f"Lai suat: {acc['interest_rate']}%/nam | Trang thai: {acc['status']}")


# ====== MỞ SỔ ======
def add_account():
    account_id = input("Nhap ma so: ").strip().upper()

    if find_account(account_id):
        print("Ma so tiet kiem da ton tai!")
        return

    name = input("Nhap ten khach hang: ").strip()
    if name == "":
        print("Ten khach hang khong duoc de trong")
        return

    try:
        balance = int(input("Nhap so tien: "))
        term = int(input("Nhap ky han (thang): "))
    except:
        print("So tien gui hoac ky han khong hop le")
        return

    if balance <= 0 or term <= 0:
        print("So tien gui hoac ky han khong hop le")
        return

    try:
        rate = float(input("Nhap lai suat: "))
    except:
        print("Lai suat khong hop le!")
        return

    if rate <= 0:
        print("Lai suat khong hop le!")
        return

    saving_accounts.append({
        "account_id": account_id,
        "customer_name": name,
        "balance": balance,
        "term_months": term,
        "interest_rate": rate,
        "status": "active"
    })

    print("Mo so thanh cong!")


# ====== CẬP NHẬT ======
def update_account():
    account_id = input("Nhap ma so: ").strip().upper()
    acc = find_account(account_id)

    if not acc:
        print("Khong tim thay ma so tiet kiem!")
        return

    if acc["status"] == "closed":
        print("Khong the cap nhat so da tat toan!")
        return

    name = input("Nhap ten moi: ").strip()
    if name == "":
        print("Ten khong hop le!")
        return

    try:
        balance = int(input("Nhap so tien moi: "))
        term = int(input("Nhap ky han moi: "))
    except:
        print("Du lieu khong hop le!")
        return

    if balance <= 0 or term <= 0:
        print("Du lieu khong hop le!")
        return

    try:
        rate = float(input("Nhap lai suat moi: "))
    except:
        print("Lai suat khong hop le!")
        return

    if rate <= 0:
        print("Lai suat khong hop le!")
        return

    acc["customer_name"] = name
    acc["balance"] = balance
    acc["term_months"] = term
    acc["interest_rate"] = rate

    print("Cap nhat thanh cong!")


# ====== TẤT TOÁN ======
def close_account():
    account_id = input("Nhap ma so: ").strip().upper()
    acc = find_account(account_id)

    if not acc:
        print("Khong tim thay ma so tiet kiem")
        return

    acc["status"] = "closed"
    print("Da tat toan so!")


# ====== TÍNH LÃI ======
def calculate_interest():
    account_id = input("Nhap ma so: ").strip().upper()
    acc = find_account(account_id)

    if not acc:
        print("Khong tim thay ma so tiet kiem")
        return

    if acc["status"] == "closed":
        print("Khong the thao tac voi so da tat toan")
        return

    interest = acc["balance"] * acc["interest_rate"] / 100 * acc["term_months"] / 12
    total = acc["balance"] + interest

    print("Tien lai:", interest)
    print("Tong tien:", total)


# ====== RÚT TRƯỚC HẠN ======
def check_early_withdraw():
    account_id = input("Nhap ma so: ").strip().upper()
    acc = find_account(account_id)

    if not acc:
        print("Khong tim thay ma so tiet kiem")
        return

    if acc["status"] == "closed":
        print("Khong the thao tac voi so da tat toan")
        return

    try:
        months = int(input("Nhap so thang thuc gui: "))
    except:
        print("So thang khong hop le!")
        return

    if months <= 0:
        print("So thang khong hop le!")
        return

    # kiểm tra rút trước hạn
    if months < acc["term_months"]:
        rate = 0.5
        print("Rut truoc han!")
    else:
        rate = acc["interest_rate"]
        print("Dung han!")

    interest = acc["balance"] * rate / 100 * months / 12
    total = acc["balance"] + interest

    print("Tien lai:", interest)
    print("Tong tien:", total)


# ====== MENU ======
def menu():
    while True:
        print("\n===== TECHBANK =====")
        print("1. Xem danh sach")
        print("2. Mo so")
        print("3. Cap nhat")
        print("4. Tat toan")
        print("5. Tinh lai")
        print("6. Rut truoc han")
        print("7. Thoat")

        choice = input("Chon: ")

        if choice == "1":
            show_accounts()
        elif choice == "2":
            add_account()
        elif choice == "3":
            update_account()
        elif choice == "4":
            close_account()
        elif choice == "5":
            calculate_interest()
        elif choice == "6":
            check_early_withdraw()
        elif choice == "7":
            print("Tam biet!")
            break
        else:
            print("Lua chon khong hop le!")


# ====== RUN ======
menu()