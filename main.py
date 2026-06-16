class BankAccount :
    bank_name ="Vietcombank"
    transaction_fee = 2000
    
    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0
        
     # Property chỉ đọc số dư
    @property
    def balance(self):
        return self.__balance
    # Property account_name
    @property
    def account_name(self):
        return self.__account_name
    
    #  Đổi tên mới
    @account_name.setter
    def account_name(self, value):
        account_name = value.strip()
        if not account_name:
            print("Tên không được để trống!!!")
            return
        self.__account_name = account_name.upper()
    
    @staticmethod
    def validate_account_number(account_number):
        return (
            account_number.isdigit() and len(account_number) ==10
        )
  
    # Nạp tiền
    def deposit(self,amount):
        if amount < 0 :
            print("Số tiền không hợp lệ!!")
            return
        
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")
        return
    
    #  rút tiền
    def withdraw(self,amount):
        try:
            if amount <= 0 :
                print("Số tiền phải lớn hơn 0")
                return
            if self.__balance < amount:
                print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
                return
        except ValueError:
            print("Số tiền không hợp lệ")
        
        total = BankAccount.transaction_fee + amount
        self.__balance -= total
        
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")
        return
    
    #  thay đổi phí giao dịch
    @classmethod
    def  update_transaction_fee(cls,new_fee):
        try:
            if new_fee<0:
                print("Phí giao dịch không được âm")   
                return
        except ValueError:
            print("Phí giao dịch không hợp lệ!!!")    
         
        cls.transaction_fee = new_fee
        
    # Hàm hiển thị
    def  display_info(self):
        print(f""" 
        --- THÔNG TIN TÀI KHOẢN ---
        Ngân hàng: {BankAccount.bank_name}
        Số tài khoản: {self.account_number}
        Tên chủ tài khoản: {self.account_name}
        Số dư hiện tại : {self.__balance:,} VND
        Phí giao dịch: {BankAccount.transaction_fee:,} VND
            """)
    pass
    

current_account = None
while True:
    print("""
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
""")
    choice = input("Nhập lựa chọn chức năng: ").strip()
    
    match choice:
        case '1':
            print("--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                account_number = input("Nhập số tài khoản 10 chữ số: ").strip()
                if not account_number:
                    print("Không được để trống số tài khoản!")
                    continue
                if not BankAccount.validate_account_number(account_number):
                    print("Số tài khoản không hợp lệ!!\n Số tài khoản phải gồm đúng 10 chữ số.")
                    continue
                break
            name = input("Nhập tên chủ tài khoản: ").strip().upper()
            
            current_account = BankAccount(
                    account_number,
                    name
                )
            print("Mở tài khoản mới thành công!!!")
        case '2':
            if not current_account :
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
            else:
                current_account.display_info()
        
        case '3':
            if not  current_account :
                print("Hệ thống chưa có thông tin tài khoản")
                continue

            print("""
        1. Nạp tiền
        2. Rút tiền
        """)
            option = input("Chọn loại giao dịch: ")
            try:
                amount = int(input("Nhập số tiền:"))
            except ValueError:
                print("Số tiền không hợp lệ")

            if option == "1":
                current_account.deposit(amount)
            elif option == "2":
                current_account.withdraw(amount)

        case '4':
            if not  current_account :
                print("Hệ thống chưa có thông tin tài khoản")
                continue
            new_name = input("Nhập tên mới: ")
            current_account.account_name = new_name
            print("Cập nhật thành công.")
            print("Tên mới:",current_account.account_name    )
        case "5":

            print(
                f"Phí giao dịch hiện tại: "
                f"{BankAccount.transaction_fee:,} VND"
            )
            new_fee = int(input("Nhập phí giao dịch mới: "))
            
            if BankAccount.update_transaction_fee(new_fee):
                print(
                    f"Đã cập nhật phí giao dịch toàn hệ thống "
                    f"thành {new_fee:,} VND"
                )
        case "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break
        case _:
            print("Lựa chọn không hợp lệ")