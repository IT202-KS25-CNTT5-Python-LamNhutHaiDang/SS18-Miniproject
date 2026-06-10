"""
HỆ THỐNG QUẢN LÝ ĐƠN HÀNG (TỔNG KHO VÀ ĐẠI LÝ)
Đáp ứng đầy đủ các yêu cầu chức năng, phi chức năng và xử lý các tình huống lỗi.
"""

def show_orders(orders_list):
    """
    Chức năng 1: Xem danh sách đơn hàng
    Truy vấn và hiển thị dữ liệu dưới dạng bảng console được căn lề chuẩn xác.
    """
    if not orders_list:
        print("\n[Thông báo]: Hiện tại chưa có đơn hàng nào trong hệ thống.\n")
        return

    print("\n" + "=" * 76)
    print(f"{'MÃ ĐƠN':<12} | {'TÊN ĐẠI LÝ':<25} | {'GIÁ TRỊ (VND)':<15} | {'TRẠNG THÁI':<12}")
    print("-" * 76)
    
    for order in orders_list:
        amount_formatted = f"{order['total_amount']:,.0f}"
        print(f"{order['id']:<12} | {order['agent_name']:<25} | {amount_formatted:<15} | {order['status']:<12}")
    print("=" * 76 + "\n")


def create_order(orders_list):
    """
    Chức năng 2: Tạo mới đơn hàng (Check-in đơn hàng)
    Ràng buộc tính toàn vẹn dữ liệu, kiểm tra trùng lặp và vòng lặp nhập số tiền.
    """
    print("\n--- TIẾP NHẬN ĐƠN HÀNG MỚI ---")
    
    order_id = input("Nhập mã đơn hàng: ").strip()
    if not order_id:
        print("[Lỗi]: Mã đơn hàng không được để trống!\n")
        return

    for order in orders_list:
        if order['id'] == order_id:
            print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (Mã lỗi: ERR-01)\n")
            return

    agent_name = input("Nhập tên đại lý: ").strip()
    if not agent_name:
        print("[Lỗi]: Tên đại lý không được để trống!\n")
        return

    while True:
        total_amount_input = input("Nhập giá trị đơn hàng: ").strip()
        try:
            total_amount = float(total_amount_input)
            if total_amount <= 0:
                print("[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0! (Mã lỗi: ERR-02)")
                continue
            break
        except ValueError:
            print("[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0! (Mã lỗi: ERR-02)")
            continue

    new_order = {
        "id": order_id,
        "agent_name": agent_name,
        "total_amount": total_amount,
        "status": "Unpaid"
    }
    
    orders_list.append(new_order)
    print(f"[Thành công]: Đơn hàng {order_id} đã được thêm vào hệ thống.\n")


def update_payment_status(orders_list):
    """
    Chức năng 3: Cập nhật trạng thái thanh toán
    Tìm kiếm và chuyển đổi trạng thái tài chính từ Unpaid sang Paid.
    """
    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    order_id = input("Nhập mã đơn hàng cần tìm: ").strip()

    found_order = None
    for order in orders_list:
        if order['id'] == order_id:
            found_order = order
            break

    if not found_order:
        print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã {order_id}! (Mã lỗi: ERR-03)\n")
        return

    if found_order['status'] == "Paid":
        print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (Mã lỗi: ERR-04)\n")
        return

    found_order['status'] = "Paid"
    print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN.\n")


def calculate_financials(orders_list):
    """
    Chức năng 4: Tính tổng doanh thu và Chiết khấu doanh nghiệp
    Trả về một bộ dữ liệu (Tuple) gồm: (Tổng doanh thu thực tế, Chiết khấu áp dụng)
    """
    total_revenue = sum(order['total_amount'] for order in orders_list if order['status'] == "Paid")
    
    if total_revenue >= 100000000:
        discount = total_revenue * 0.05
    else:
        discount = 0.0

    print("\n" + "=" * 40)
    print("BÁO CÁO TÀI CHÍNH CUỐI NGÀY".center(40))
    print("-" * 40)
    print(f"Tổng doanh thu thực tế: {total_revenue:,.0f} VND")
    print(f"Chiết khấu áp dụng:     {discount:,.0f} VND")
    print(f"Doanh thu thuần thực:   {(total_revenue - discount):,.0f} VND")
    print("" * 40)

    return (total_revenue, discount)


def main():
    """
    Hàm điều hướng chính (Menu điều khiển vòng lặp tương tác)
    Lưu trữ cấu trúc dữ liệu gốc và kiểm soát lỗi nhập dữ liệu tại menu.
    """
    orders_list = [
        {"id": "HD01", "agent_name": "Đại lý Miền Bắc", "total_amount": 45000000.0, "status": "Paid"},
        {"id": "HD02", "agent_name": "Đại lý Miền Nam", "total_amount": 60000000.0, "status": "Unpaid"},
        {"id": "HD03", "agent_name": "Đại lý Miền Trung", "total_amount": 55000000.0, "status": "Paid"}
    ]

    while True:
        print("====== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG (MENU) ======")
        print("1. Xem danh sách đơn hàng")
        print("2. Tạo mới đơn hàng (Check-in đơn hàng)")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu và Chiết khấu doanh nghiệp")
        print("5. Thoát hệ thống")
        print("==============================================")
        
        choice = input("Vui lòng chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_orders(orders_list)
            case "2":
                create_order(orders_list)
            case "3":
                update_payment_status(orders_list)
            case "4":
                calculate_financials(orders_list)
            case "5":
                print("\n[Thành công]: Hệ thống đã tắt an toàn. Hẹn gặp lại bạn!")
                break
            case _:
                print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5! (Mã lỗi: ERR-05)\n")


if __name__ == "__main__":
    main()