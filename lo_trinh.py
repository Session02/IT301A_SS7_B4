"""Ahamove Route: các hàm nghiệp vụ (không gọi input()/print()).

Lộ trình là list tên các điểm dừng theo thứ tự đi. Vị trí tính từ 1 (cho người dùng), chỉ số trong list tính từ 0.
Mọi thao tác dịch hoặc đổi chỗ làm bằng chỉ số, tại chỗ; không dùng insert, pop(i), reverse(), [::-1], reversed(), cắt lát.
"""

MSG_EMPTY_NAME = "Lỗi: Tên điểm dừng không được để trống"
MSG_EMPTY_ROUTE = "Lỗi: Lộ trình đang rỗng"


def make_route():
    # Bản sao 5 điểm dừng mẫu; mỗi lần gọi là một list mới
    return ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def check_name(text):
    # Chuẩn hóa tên điểm dừng (bỏ khoảng trắng thừa ở đầu, cuối, giữa các từ); tên trống thì trả về None
    name = " ".join(text.split())
    return name if name != "" else None


def parse_position(text, low, high):
    # Đổi chuỗi thành vị trí nguyên trong [low, high]; sai (không phải số nguyên hoặc ngoài khoảng) thì trả về None
    text = text.strip()
    if text == "" or not text.isascii() or not text.isdigit():
        return None
    value = int(text)
    return value if low <= value <= high else None


def insert_stop(route, position, name):
    # Chèn name để nó ở vị trí position (1 đến n + 1). Trả về số điểm phải dịch = n - position + 1.
    # Dịch TỪ CUỐI VỀ ĐẦU: đi từ đầu tới sẽ ghi đè điểm chưa kịp dịch (mất điểm dừng).
    count = len(route)
    route.append(name)                          # thêm một ô ở cuối để có chỗ cho điểm dịch ra (append không phải insert)
    shifted = 0
    for j in range(count, position - 1, -1):    # j từ ô cuối mới (chỉ số count) xuống ô position
        route[j] = route[j - 1]
        shifted += 1
    route[position - 1] = name
    return shifted


def remove_stop(route, position):
    # Xóa điểm ở vị trí position (1 đến n). Trả về (tên điểm đã xóa, số điểm phải dịch = n - position).
    # Dịch TỪ TRƯỚC RA SAU: mỗi điểm phía sau tiến lên một ô, rồi bỏ ô thừa ở cuối
    count = len(route)
    name = route[position - 1]
    shifted = 0
    for j in range(position - 1, count - 1):
        route[j] = route[j + 1]
        shifted += 1
    route.pop()                                 # bỏ ô cuối thừa (pop() không có chỉ số)
    return name, shifted


def reverse_range(route, left, right):
    # Đảo đoạn route[left..right] (chỉ số 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số đi vào giữa.
    # Trả về số lần đổi chỗ = (right - left + 1) // 2; đoạn rỗng hoặc một điểm thì 0 lần
    swaps = 0
    while left < right:
        route[left], route[right] = route[right], route[left]
        left += 1
        right -= 1
        swaps += 1
    return swaps


def reverse_route(route):
    # Đảo ngược cả lộ trình; trả về số lần đổi chỗ (n // 2)
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    # Cho tài xế bắt đầu từ điểm thứ k (1 đến n): các điểm trước đó dời xuống cuối, giữ thứ tự.
    # Gợi ý: ba lần đảo đoạn. Gọi m = k - 1 là số điểm phải dời xuống cuối, A = route[0..m-1], B = route[m..n-1]:
    #   đảo A, đảo B, rồi đảo cả lộ trình:  (A^R B^R)^R = B A
    # Tại chỗ, bộ nhớ phụ O(1) (cách cắt lát route[k - 1:] + route[:k - 1] phải tạo list mới O(n)).
    # Trả về tổng số lần đổi chỗ
    count = len(route)
    moved = k - 1
    if count == 0 or moved == 0:
        return 0                                # bắt đầu từ điểm 1: giữ nguyên
    swaps = reverse_range(route, 0, moved - 1)          # lần 1: đảo A
    swaps += reverse_range(route, moved, count - 1)     # lần 2: đảo B
    swaps += reverse_range(route, 0, count - 1)         # lần 3: đảo cả lộ trình
    return swaps
