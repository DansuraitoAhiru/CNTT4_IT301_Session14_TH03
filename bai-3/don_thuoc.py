"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book



def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    items = text.split(",")
    order = []   # Danh sách thuốc sau khi kiểm tra
    da_gap = set()  # Lưu mã thuốc để kiểm tra trùng

    for item in items: 
        item = item.strip() 
        parts = item.lower().rsplit(" x", 1)   # tách theo x, phải lower, rsplit("x", 1) để tách từ bên phải, tối đa 1 lần vì trong file có cả X và x, sv ko
        
        if len(parts) != 2:  # nếu mà ko lấy ra đc tên với số lượng thì chắc chắn nhập sai
            raise ValueError(f"Dòng thuốc sai dạng: {item}")
        ma_thuoc = parts[0].strip().upper()    # Lấy mã thuốc
        so_luong_text = parts[1].strip()    # Lấy số lượng dạng chuỗi
        
        if (not ma_thuoc.isalnum() or not 2 <= len(ma_thuoc) <= 8 or not so_luong_text.isdigit()): # isalnum() kiểm tra chuỗi có chứa đúng chữ cái và chữ số hay ko
            raise ValueError(f"Dòng thuốc sai dạng: {item}")
        so_luong = int(so_luong_text)   
        if not 1 <= so_luong <= 10:
            raise ValueError(f"Dòng thuốc sai dạng: {item}")
        
        if ma_thuoc in da_gap:  # Kiểm tra thuốc đã xuất hiện chưa
            raise ValueError(f"Thuốc lặp trong đơn: {ma_thuoc}")
        
        da_gap.add(ma_thuoc)                # Đánh dấu thuốc đã gặp
        order.append((ma_thuoc, so_luong))  # Thêm thuốc vào danh sách
    return order   # Trả về danh sách thuốc


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = "".join(phone_text.split())     # Xóa toàn bộ khoảng trắng trong SĐT, vd ai sv nhập 0123 456 789 chẳng hạn
    if len(phone) != 10 or not phone.isdigit() or phone[0] != "0":
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    items = parse_items(items_text)  # Kiểm tra danh sách thuốc trước
    ma = f"DT{book['next']:04d}"     # tạo mã đơn từ khóa next

    book["orders"][ma] = {  
        "phone": phone,
        "items": items
    }

    book["by_phone"].setdefault(phone, []).append(ma)  # Thêm mã đơn vào khách
    book["next"] += 1       # Tăng mã tiếp theo sau khi tạo thành công
    return ma  


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = "".join(phone_text.split())
    if phone not in book["by_phone"]:       # Kiểm tra khách có đơn không
        raise ValueError(f"Khách {phone} chưa có đơn")

    return book["by_phone"][phone].copy()   # Trả danh sách mã đơn


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    phone = "".join(phone_text.split())
    if phone not in book["by_phone"]:       # Kiểm tra khách có đơn không
        raise ValueError(f"Khách {phone} chưa có đơn")

    totals = {}    # lưu lại tổng số lượng từng thuốc
    for ma in book["by_phone"][phone]:      # Duyệt đơn của khách
        items = book["orders"][ma]["items"] # Lấy danh sách thuốc trong đơn
        for ma_thuoc, so_luong in items:    # Duyệt từng thuốc
            if ma_thuoc not in totals:      # Nếu thuốc chưa có
                totals[ma_thuoc] = 0        # Khởi tạo tổng bằng 0
            totals[ma_thuoc] += so_luong    # Cộng số lượng thuốc

    top = None    # biến lưu loại thuốc có tổng số lượng lớn nhất
    for ma_thuoc, tong in totals.items():   # Duyệt kết quả đã thống kê
        if top is None or tong > top[1]:
            top = (ma_thuoc, tong)  # Giữ thuốc xuất hiện trước nếu bằng nhau
    return top  # Trả về mã thuốc và tổng số lượng


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    ma = order_text.strip().upper()  
    if ma not in book["orders"]:  # Kiểm tra đơn có tồn tại không
        raise ValueError(f"Không có đơn {ma}")

    phone = book["orders"][ma]["phone"]   # Lấy số điện thoại của đơn
    del book["orders"][ma]     # Xóa đơn khỏi dict orders, dùng del thì xóa cả key-value lun
    
    book["by_phone"][phone].remove(ma)   # rồi xóa mã đơn khỏi danh sách khách thì chỉ cần xóa 1 phần tử trong list thôi
    if len(book["by_phone"][phone]) == 0:    # Kiểm tra khách còn đơn không
        del book["by_phone"][phone]          # Xóa khách nếu không còn đơn
    return phone    