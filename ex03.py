# 1. PHÂN TÍCH INPUT/OUTPUT:
#   - Input: Danh sách 'cart_items' chứa thông tin sản phẩm và các lựa chọn, 
#     thông tin do người dùng nhập từ bàn phím.
#   - Output: Thông tin chi tiết giỏ hàng, tổng tiền và trạng thái cập nhật sản phẩm.

# 2. ĐỀ XUẤT GIẢI PHÁP:
#   - Dùng vòng lặp 'while True' tạo menu và cấu trúc 'match-case' để chọn chức năng.
#   - Sử dụng các phương thức xử lý danh sách cơ bản như '.append()' và '.remove()'.

# 3. THIẾT KẾ THUẬT TOÁN:
#   - Chức năng 1: Duyệt danh sách, tính tiền từng món và cộng dồn vào tổng tiền.
#   - Chức năng 2: Thu thập thông tin từ bàn phím và dùng .append() để thêm vào cuối list.
#   - Chức năng 3: Tìm sản phẩm dựa trên vị trí index hoặc mã để gán số lượng mới.
#   - Chức năng 4: Xác định sản phẩm cần xóa và loại bỏ khỏi danh sách.
#   - Chức năng 5: Thoát khỏi vòng lặp.

cart_items = []
while True:
    print("+===========================================+")
    print("         SHOPEE CART MANAGEMENT SYSTEM       ")
    print("+===========================================+")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật số lượng của 1 sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("+============================================+")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            total_price = 0
            for item in cart_items:
                subtotal = item[2] * item[3]
                total_price += subtotal
                print(f"Mã: {item[0]} | Tên: {item[1]} | SL: {item[2]} | Giá: {item[3]} | Tổng: {subtotal}")
            print("Tổng tiền giỏ hàng:", total_price)

        case "2":
            new_id = input("Nhập mã sản phẩm: ")
            new_name = input("Nhập tên sản phẩm: ")
            new_qty = int(input("Nhập số lượng: "))
            new_price = int(input("Nhập giá tiền: "))
            cart_items.append([new_id, new_name, new_qty, new_price])
            print("Đã thêm sản phẩm thành công!")

        case "3":
            update_id = input("Nhập mã sản phẩm cần sửa: ")
            update_qty = int(input("Nhập số lượng mới: "))
            
            for item in cart_items:
                if item[0] == update_id:
                    item[2] = update_qty
            print("Đã cập nhật số lượng thành công!")

        case "4":
            delete_id = input("Nhập mã sản phẩm cần xóa: ")
            
            for item in cart_items:
                if item[0] == delete_id:
                    cart_items.remove(item)
            print("Đã xóa sản phẩm thành công!")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")