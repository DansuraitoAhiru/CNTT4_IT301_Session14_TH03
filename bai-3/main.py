"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""
from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    book = make_book()    # Khởi tạo sổ đơn thuốc
    while True:                                        
        show_menu()                             
        choice = input("Chọn chức năng (1-4): ").strip() 

        match choice:                    
            case "1":
                phone = input("Số điện thoại: ")            
                items = input("Thuốc: ")                
                try:
                    ma_don = add_order(book, phone, items)  # thử gọi hàm tạo đơn
                    print(f"Đã tạo đơn {ma_don}.")          # Thông báo thành công
                except ValueError as error:
                    print(f"Lỗi: {error}")       # In lỗi nếu dữ liệu sai

            case "2":
                phone = input("Số điện thoại: ")
                print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
                sub_choice = input("Chọn: ").strip()
                match sub_choice: 
                    case "1":
                        try:
                            orders = orders_of(book, phone) # Lấy danh sách đơn
                            print("Các đơn: " + ", ".join(orders))
                        except ValueError as error:
                            print(f"Lỗi: {error}")

                    case "2":
                        try:
                            medicine = top_medicine(book, phone) # Tìm thuốc mua nhiều nhất
                            print(f"Mua nhiều nhất: {medicine[0]} ({medicine[1]})")
                        except ValueError as error:
                            print(f"Lỗi: {error}")

                    case _:
                        print("Lựa chọn không hợp lệ.")

            case "3":
                order = input("Mã đơn: ")   
                try:
                    phone = cancel_order(book, order)
                    print(f"Đã hủy đơn của khách {phone}.")
                except ValueError as error:
                    print(f"Lỗi: {error}") 
                              
            case "4":
                print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
                break    
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")



if __name__ == "__main__":
    main()