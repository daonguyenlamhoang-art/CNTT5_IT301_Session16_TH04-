"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    error_msg = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
    raw = str(text).strip().upper()
    if len(raw) < 2:
        raise ValueError(error_msg)
    row_part = raw[:-1]
    col = raw[-1]
    if not (row_part.isascii() and row_part.isdigit()) or col not in "ABCDEF":
        raise ValueError(error_msg)
    row = int(row_part)
    if row < 1 or row > 40:
        raise ValueError(error_msg)
    return (row, col)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    target = str(name).strip().lower()
    for i in range(len(GROUPS)):
        if GROUPS[i].lower() == target:
            return i
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def boarding_key(passenger):
    """Khóa so sánh 3 tiêu chí: hạng nhóm tăng, hàng ghế giảm (-row), chữ ghế tăng."""
    row, col = parse_seat(passenger[2])
    return (group_rank(passenger[1]), -row, col)


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    # Kiểm tra mã vé dạng VJ + 4 chữ số
    clean_ticket = str(ticket).strip().upper()
    if len(clean_ticket) != 6 or clean_ticket[:2] != "VJ" or not (clean_ticket[2:].isascii() and clean_ticket[2:].isdigit()):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    # Kiểm tra trùng mã vé
    for item in passengers:
        if item[0].upper() == clean_ticket:
            raise ValueError("Hành khách đã check-in: " + clean_ticket)

    # Chuẩn hóa nhóm và ghế
    rank = group_rank(group)
    clean_group = GROUPS[rank]
    row, col = parse_seat(seat)
    clean_seat = "%d%s" % (row, col)

    # Kiểm tra trùng ghế
    for item in passengers:
        if item[2].upper() == clean_seat:
            raise ValueError("Ghế %s đã có người" % clean_seat)

    passengers.append([clean_ticket, clean_group, clean_seat])
    return clean_ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Chép từng hành khách để việc xếp không làm đổi danh sách check-in gốc
    result = [item[:] for item in passengers]
    for i in range(1, len(result)):
        key_item = result[i]
        key_val = boarding_key(key_item)
        j = i - 1
        while j >= 0 and boarding_key(result[j]) > key_val:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key_item
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)
    if n == 0:
        raise ValueError("Không còn khách chờ")
    error_msg = "Số khách phải từ 1 đến %d" % n
    try:
        k = int(str(k_text).strip())
    except ValueError:
        raise ValueError(error_msg)
    if k < 1 or k > n:
        raise ValueError(error_msg)

    ordered = boarding_order(passengers)
    invited = [item[0] for item in ordered[:k]]
    invited_set = set(invited)
    # Xóa tại chỗ những khách đã mời ra khỏi danh sách chờ
    passengers[:] = [item for item in passengers if item[0] not in invited_set]
    return invited
