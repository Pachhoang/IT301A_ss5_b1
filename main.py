"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier

EMPTY = "Chưa có hóa đơn nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if not bills:
        print(EMPTY)
        return
    for number, amount in enumerate(bills, start=1):
        print(f"{number}. {money(amount)}")
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def add_menu(bills):
    """Chức năng 2: hỏi số tiền, thêm vào cuối lịch sử; in kết quả hoặc "Lỗi: <thông báo>"."""
    amount_text = input("Số tiền hóa đơn (đồng): ")
    try:
        amount = add_bill(bills, amount_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    try:
        points = total_points(bills)
    except RecursionError:
        # Hóa đơn đã được thêm; chỉ phần tính điểm vượt giới hạn độ sâu đệ quy nên báo riêng, không gọi là lỗi thêm.
        print(f"Đã thêm hóa đơn {money(amount)}. Lịch sử quá dài để tính điểm bằng đệ quy.")
        return
    print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {points}.")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    threshold_text = input("Ngưỡng (đồng): ").strip()
    # Chỉ nhận chữ số 0-9 và phải lớn hơn 0.
    if threshold_text == "" or any(char not in "0123456789" for char in threshold_text) or int(threshold_text) == 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    threshold = int(threshold_text)
    print(f"Có {count_big(bills, threshold)} hóa đơn từ {money(threshold)} trở lên.")


def largest_menu(bills):
    """Chức năng 4: in hóa đơn lớn nhất; rỗng in "Chưa có hóa đơn nào."."""
    biggest = largest(bills)
    if biggest is None:
        print(EMPTY)
        return
    print(f"Hóa đơn lớn nhất: {money(biggest)}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()
    actions = {"1": show_history, "2": add_menu, "3": count_menu, "4": largest_menu}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Hết dữ liệu nhập: thoát êm thay vì báo lỗi.
            break
        if choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        if choice in actions:
            try:
                actions[choice](bills)
            except RecursionError:
                # Lịch sử quá dài (cỡ nghìn hóa đơn) vượt giới hạn độ sâu đệ quy của Python:
                # báo lỗi và quay về menu thay vì dừng chương trình.
                print("Lỗi: Lịch sử quá dài để tính bằng đệ quy")
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
