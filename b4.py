order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    # INPUT: choice = lựa chọn menu chính
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice == "1":
        print("\n--- DANH SÁCH ĐƠN HÀNG ---")
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")
    elif choice == "2":
        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            # INPUT: sub_choice = lựa chọn menu con
            sub_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
            if sub_choice == "1":

                # INPUT: order_code = mã đơn hàng
                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                # INPUT: order_status = trạng thái đơn hàng
                order_status = input("Nhập trạng thái đơn hàng: ").strip().upper()

                new_order = f"{order_code} - {order_status}"
                order_list.append(new_order)
                print("Thêm đơn hàng thành công!")
            elif sub_choice == "2":

                # INPUT: position = vị trí đơn hàng cần sửa
                position = input("Nhập vị trí cần sửa: ").strip()
                if position.isdigit():
                    position = int(position)
                    index = position - 1
                    if 0 <= index < len(order_list):
                        # INPUT: order_code = mã đơn mới
                        order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                        # INPUT: order_status = trạng thái mới
                        order_status = input("Nhập trạng thái mới: ").strip().upper()
                        order_list[index] = f"{order_code} - {order_status}"
                        print("Cập nhật đơn hàng thành công!")
                    else:
                        print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    print("Vị trí không hợp lệ!")
            elif sub_choice == "3":
                # INPUT: position = vị trí cần xóa
                position = input("Nhập vị trí cần xóa: ").strip()
                if position.isdigit():
                    position = int(position)
                    index = position - 1
                    if 0 <= index < len(order_list):
                        removed_order = order_list.pop(index)
                        print(f"Đã xóa đơn hàng: {removed_order}")
                    else:
                        print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    print("Vị trí không hợp lệ!")
            elif sub_choice == "4":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    elif choice == "3":
        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0

        for order in order_list:
            parts = order.split(" - ")
            status = parts[1]
            if status == "PENDING":
                pending_count += 1
            elif status == "DELIVERING":
                delivering_count += 1
            elif status == "COMPLETED":
                completed_count += 1
            elif status == "CANCELLED":
                cancelled_count += 1
        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {pending_count}")
        print(f"DELIVERING: {delivering_count}")
        print(f"COMPLETED: {completed_count}")
        print(f"CANCELLED: {cancelled_count}")
        print(f"Tổng số đơn hàng: {len(order_list)}")
    elif choice == "4":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")