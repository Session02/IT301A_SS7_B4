"""Kiểm tra tự viết cho bài Ahamove Route (6 mục)."""
import inspect
import random
import re
import subprocess
import sys
import time

import lo_trinh as lt

results = []


def check(name, condition):
    results.append((name, bool(condition)))
    print(("ĐẠT  " if condition else "TRƯỢT"), name)


def code_of(func):
    # Mã nguồn hàm đã bỏ chú thích (để kiểm tra các lời gọi bị cấm)
    return "\n".join(line.split("#")[0] for line in inspect.getsource(func).splitlines())


route = lt.make_route()
check("1. make_route: 5 điểm, mỗi lần gọi là list mới; check_name bỏ khoảng trắng thừa, tên trống trả None",
      len(route) == 5 and route[0] == "Kho Quận 1" and lt.make_route() is not route
      and lt.check_name("  Vincom   Đồng  Khởi ") == "Vincom Đồng Khởi"
      and lt.check_name("   ") is None and lt.check_name("") is None)

# 2. insert_stop: đúng thứ tự, không mất điểm, số điểm dịch = n - vị trí + 1; đối chiếu list.insert (chỉ trong test)
ok = True
for n in range(0, 8):
    for position in range(1, n + 2):
        items = [f"S{i}" for i in range(n)]
        expected = list(items)
        expected.insert(position - 1, "NEW")
        shifted = lt.insert_stop(items, position, "NEW")
        ok = ok and items == expected and shifted == n - position + 1
check("2. insert_stop: vị trí 1 đến n + 1, n từ 0 đến 7: đúng thứ tự, không mất điểm, dịch n - vị trí + 1",
      ok and lt.insert_stop(lt.make_route(), 1, "X") == 5 and lt.insert_stop(lt.make_route(), 6, "X") == 0
      and lt.insert_stop(lt.make_route(), 2, "X") == 4)

ok = True
for n in range(1, 8):
    for position in range(1, n + 1):
        items = [f"S{i}" for i in range(n)]
        expected = list(items)
        expected_name = expected.pop(position - 1)
        name, shifted = lt.remove_stop(items, position)
        ok = ok and items == expected and name == expected_name and shifted == n - position
check("3. remove_stop: vị trí 1 đến n, n từ 1 đến 7: đúng thứ tự, trả tên đã xóa, dịch n - vị trí; xóa cuối dịch 0",
      ok and lt.remove_stop(lt.make_route(), 5) == ("Thảo Điền", 0))

ok = True
for n in range(0, 9):
    items = [f"S{i}" for i in range(n)]
    copy = list(items)
    swaps = lt.reverse_route(copy)
    ok = ok and copy == list(reversed(items)) and swaps == n // 2
    for k in range(1, n + 1):
        copy = list(items)
        target = copy
        swaps = lt.rotate_route(copy, k)
        ok = ok and copy == items[k - 1:] + items[:k - 1] and copy is target
        m = k - 1
        expected_swaps = 0 if m == 0 else m // 2 + (n - m) // 2 + n // 2
        ok = ok and swaps == expected_swaps
five = lt.make_route()
lt.rotate_route(five, 3)
check("4. reverse_route, rotate_route đúng với n từ 0 đến 8 và mọi k (tại chỗ); xoay k = 3 trên 5 điểm mẫu; k = 1 giữ nguyên",
      ok and five == ["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"])

big = [f"D{i}" for i in range(200000)]
expected_big = big[777:] + big[:777]          # chỉ dùng trong test để đối chiếu
start = time.perf_counter()
lt.rotate_route(big, 778)
elapsed = time.perf_counter() - start
source = "\n".join(code_of(f) for f in (lt.insert_stop, lt.remove_stop, lt.reverse_range, lt.reverse_route, lt.rotate_route))
banned_calls = ("insert(", ".reverse(", "[::-1]", "reversed(", "copy(", "list(", "sorted(")
slice_found = re.search(r"\[[^\]\n]*:[^\]\n]*\]", source) is not None
pop_with_index = re.search(r"\.pop\([^)]", source) is not None
check("5. Xoay 200.000 điểm dưới 2 giây, kết quả đúng; mã nguồn không dùng insert, pop(i), reverse(), [::-1], reversed(), cắt lát",
      big == expected_big and elapsed < 2 and not any(w in source for w in banned_calls)
      and not slice_found and not pop_with_index)


def run_main(lines):
    return subprocess.run([sys.executable, "main.py"], input="\n".join(lines) + "\n",
                          capture_output=True, text=True, timeout=20).stdout


out = run_main(["1", "2", "2", "Vincom Đồng Khởi", "2", "9", "X", "2", "abc", "X", "2", "3", "   ",
                "3", "9", "3", "6", "4", "2", "7", "4", "2", "3", "4", "1", "4", "7", "9", "1", "5"])
expected = [
    "1. Kho Quận 1 -> 2. Chợ Bến Thành -> 3. Nhà thờ Đức Bà -> 4. Landmark 81 -> 5. Thảo Điền",
    "Đã chèn vào vị trí 2 (dịch 4 điểm).", "Lỗi: Vị trí phải từ 1 đến 7", lt.MSG_EMPTY_NAME,
    "Lỗi: Vị trí phải từ 1 đến 6", "Đã xóa Thảo Điền (dịch 0 điểm).", "Đã bắt đầu từ điểm thứ 3 (đổi chỗ 4 lần).",
    "Đã đảo ngược lộ trình (đổi chỗ 2 lần).", "Lựa chọn không hợp lệ.",
    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Tạm biệt!",
]
# xóa hết điểm rồi xóa, xoay, đảo, xem lộ trình rỗng
out_empty = run_main(["3", "1", "3", "1", "3", "1", "3", "1", "3", "1", "3", "1", "4", "2", "4", "1", "1", "5"])
check("6. main.py chạy đúng màn hình mẫu của đề; lộ trình rỗng khi xóa, xoay, đảo, xem không lỗi; không dừng vì lỗi",
      all(e in out for e in expected) and "Traceback" not in out + out_empty
      and lt.MSG_EMPTY_ROUTE in out_empty and "Đã đảo ngược lộ trình (đổi chỗ 0 lần)." in out_empty
      and "Lộ trình đang rỗng." in out_empty)

passed = sum(ok for _, ok in results)
print(f"\nĐạt {passed}/{len(results)} mục")
sys.exit(0 if passed == len(results) else 1)
