"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]

BILL_ERROR = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    # Cơ sở: lịch sử rỗng thì 0 điểm.
    if len(bills) == 0:
        return 0
    # Bước đệ quy: tổng điểm của phần còn lại (ngắn đi 1 hóa đơn, tiến về cơ sở).
    rest_points = total_points(bills[1:])
    # Phần ghép: điểm của hóa đơn đầu cộng điểm phần còn lại. Dưới 10.000đ được 0 điểm.
    return bills[0] // 10000 + rest_points


def count_big(bills, threshold):
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp."""
    # Cơ sở: lịch sử rỗng thì không có hóa đơn nào.
    if len(bills) == 0:
        return 0
    # Bước đệ quy: đếm trong phần còn lại, ngắn đi 1 hóa đơn.
    rest_count = count_big(bills[1:], threshold)
    # Phần ghép: hóa đơn đầu bằng hoặc vượt ngưỡng thì cộng thêm 1.
    if bills[0] >= threshold:
        return rest_count + 1
    return rest_count


def largest(bills):
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max()."""
    # Cơ sở 1: lịch sử rỗng thì không có hóa đơn nào.
    if len(bills) == 0:
        return None
    # Cơ sở 2: một hóa đơn thì chính nó là lớn nhất, và đây là điểm dừng thật sự của đệ quy.
    if len(bills) == 1:
        return bills[0]
    # Gọi đệ quy ĐÚNG MỘT LẦN rồi lưu kết quả vào biến (gọi hai lần sẽ làm số lời gọi nhân đôi mỗi tầng).
    rest_largest = largest(bills[1:])
    # Phần ghép: lấy số lớn hơn giữa hóa đơn đầu và lớn nhất của phần còn lại.
    if bills[0] > rest_largest:
        return bills[0]
    return rest_largest


def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""
    text = amount_text.strip()
    # Chỉ nhận chữ số 0-9: loại số thực ("12.5"), số âm ("-1000"), chữ và chuỗi rỗng.
    if text == "" or any(char not in "0123456789" for char in text):
        raise ValueError(BILL_ERROR)
    amount = int(text)
    if not 1000 <= amount <= 5000000:
        raise ValueError(BILL_ERROR)
    # Kiểm tra xong mới ghi, nên lỗi không làm đổi lịch sử.
    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
