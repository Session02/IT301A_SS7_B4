from lo_trinh import (
    MSG_EMPTY_NAME, MSG_EMPTY_ROUTE,
    check_name, insert_stop, make_route, parse_position, remove_stop, reverse_route, rotate_route,
)

MAIN_MENU = """===== AHAMOVE - LỘ TRÌNH HÔM NAY =====
1. Xem lộ trình
2. Chèn điểm dừng
3. Xóa điểm dừng
4. Sắp lại lộ trình
5. Thoát"""
BAD_SUB = "Lựa chọn không hợp lệ."
BAD_MAIN = "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."


def show_route(route):
    if not route:
        print("Lộ trình đang rỗng.")
        return
    print(" -> ".join(f"{index}. {stop}" for index, stop in enumerate(route, start=1)))


def add_stop(route):
    position_text = input("Vị trí chèn: ")
    name_text = input("Tên điểm dừng: ")
    high = len(route) + 1
    position = parse_position(position_text, 1, high)
    if position is None:
        print(f"Lỗi: Vị trí phải từ 1 đến {high}")
        return
    name = check_name(name_text)
    if name is None:
        print(MSG_EMPTY_NAME)
        return
    shifted = insert_stop(route, position, name)
    print(f"Đã chèn vào vị trí {position} (dịch {shifted} điểm).")


def delete_stop(route):
    if not route:
        print(MSG_EMPTY_ROUTE)
        return
    position = parse_position(input("Vị trí xóa: "), 1, len(route))
    if position is None:
        print(f"Lỗi: Vị trí phải từ 1 đến {len(route)}")
        return
    name, shifted = remove_stop(route, position)
    print(f"Đã xóa {name} (dịch {shifted} điểm).")


def rearrange(route):
    print("1. Đảo ngược  2. Bắt đầu từ điểm thứ k")
    choice = input("Chọn thao tác: ").strip()
    if choice == "1":
        print(f"Đã đảo ngược lộ trình (đổi chỗ {reverse_route(route)} lần).")
    elif choice == "2":
        if not route:
            print(MSG_EMPTY_ROUTE)
            return
        k = parse_position(input("Bắt đầu từ điểm thứ: "), 1, len(route))
        if k is None:
            print(f"Lỗi: Vị trí phải từ 1 đến {len(route)}")
            return
        print(f"Đã bắt đầu từ điểm thứ {k} (đổi chỗ {rotate_route(route, k)} lần).")
    else:
        print(BAD_SUB)


def main():
    route = make_route()
    handlers = {"1": show_route, "2": add_stop, "3": delete_stop, "4": rearrange}
    first = True
    while True:
        if not first:
            print()
        first = False
        print(MAIN_MENU)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "5":
                print("Tạm biệt!")
                return
            if choice in handlers:
                handlers[choice](route)
            else:
                print(BAD_MAIN)
        except EOFError:  # hết dữ liệu nhập thì thoát êm
            return


if __name__ == "__main__":
    main()
