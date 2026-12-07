# Phân tích: Ahamove Route CLI

Lộ trình là list tên các điểm dừng. Vị trí người dùng nhập tính từ 1, chỉ số trong list tính từ 0 (vị trí p ứng với chỉ số p - 1). Gọi n là số điểm dừng trước thao tác.

## 1. Input / Output của từng chức năng

| Chức năng | Input | Output trường hợp thường | Các bẫy |
|---|---|---|---|
| 1. Xem lộ trình | không có | `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...` | Lộ trình rỗng: `Lộ trình đang rỗng.` |
| 2. Chèn điểm dừng | vị trí (1 đến n + 1), tên | `Đã chèn vào vị trí 2 (dịch 4 điểm).` | Vị trí ngoài khoảng hoặc không phải số nguyên: `Lỗi: Vị trí phải từ 1 đến <n + 1>` (ví dụ 7 khi đang có 6 điểm). Tên trống: `Lỗi: Tên điểm dừng không được để trống`. Chèn cuối dịch 0 điểm, chèn đầu dịch n điểm |
| 3. Xóa điểm dừng | vị trí (1 đến n) | `Đã xóa <tên> (dịch <k> điểm).` | Vị trí ngoài khoảng hoặc không phải số nguyên: `Lỗi: Vị trí phải từ 1 đến <n>`. Lộ trình rỗng: `Lỗi: Lộ trình đang rỗng`. Xóa điểm cuối dịch 0 điểm |
| 4.1 Đảo ngược | không có | `Đã đảo ngược lộ trình (đổi chỗ <s> lần).` | Rỗng hoặc một điểm: giữ nguyên, 0 lần đổi chỗ |
| 4.2 Bắt đầu từ điểm thứ k | k (1 đến n) | `Đã bắt đầu từ điểm thứ <k> (đổi chỗ <s> lần).` | k = 1: giữ nguyên (0 lần đổi chỗ). k = n: điểm cuối lên đầu. k sai: `Lỗi: Vị trí phải từ 1 đến <n>`. Lộ trình rỗng: `Lỗi: Lộ trình đang rỗng` |
| Menu phụ sai | | `Lựa chọn không hợp lệ.` | |
| 5. Thoát | không có | `Tạm biệt!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```
route = make_route()
lặp mãi:
    in menu chính, nhập lựa chọn
    5: in lời tạm biệt, dừng
    1: in lộ trình (hoặc "Lộ trình đang rỗng.")
    2: nhập vị trí, nhập tên
       vị trí sai -> báo lỗi (khoảng 1 đến n + 1); tên trống -> báo lỗi
       k = insert_stop(route, vị trí, tên); in số điểm đã dịch
    3: rỗng -> báo lỗi; nhập vị trí, sai -> báo lỗi (khoảng 1 đến n)
       tên, k = remove_stop(route, vị trí); in tên và số điểm đã dịch
    4: hỏi 1 hoặc 2
       1: s = reverse_route(route); in số lần đổi chỗ
       2: rỗng -> báo lỗi; nhập k, sai -> báo lỗi
          s = rotate_route(route, k); in số lần đổi chỗ
       khác: "Lựa chọn không hợp lệ."
    khác: thông báo menu chính sai
```

Mọi lỗi nhập đều in thông báo rồi quay lại menu chính, chương trình không dừng.

## 3. Số điểm phải dịch khi chèn và xóa

- **Chèn ở vị trí p** (1 đến n + 1): các điểm từ vị trí p đến n phải lùi một ô, tức dịch **n - p + 1** điểm.
- **Xóa ở vị trí p** (1 đến n): các điểm từ vị trí p + 1 đến n phải tiến lên một ô, tức dịch **n - p** điểm.

| Thao tác | n = 5: vị trí 1 | n = 5: giữa | n = 5: cuối | n = 1000: vị trí 1 | n = 1000: giữa | n = 1000: cuối |
|---|---|---|---|---|---|---|
| Chèn | 5 (p = 1) | 3 (p = 3) | 0 (p = 6) | 1000 (p = 1) | 500 (p = 501) | 0 (p = 1001) |
| Xóa | 4 (p = 1) | 2 (p = 3) | 0 (p = 5) | 999 (p = 1) | 499 (p = 501) | 0 (p = 1000) |

(Các số trong bảng lấy từ chương trình, khớp công thức; ví dụ chèn vào vị trí 2 của 5 điểm: 5 - 2 + 1 = 4, đúng với `dịch 4 điểm` trong màn hình mẫu của đề.)

**Big-O:** chèn và xóa **O(n)** thời gian ở trường hợp xấu nhất (ở đầu, phải dịch gần cả lộ trình) và trung bình (giữa); **O(1)** ở trường hợp tốt nhất (ở cuối, không dịch gì). Bộ nhớ phụ O(1) (riêng chèn có thêm một ô ở cuối list).

**Vòng dịch đúng chiều (bẫy 2):**

- **Chèn: dịch từ cuối về đầu.** Lộ trình `[A, B, C]`, chèn `N` vào vị trí 2. Thêm một ô ở cuối: `[A, B, C, _]`. Đúng: `route[3] = route[2]` được `[A, B, C, C]`, rồi `route[2] = route[1]` được `[A, B, B, C]`, rồi đặt `route[1] = N` được `[A, N, B, C]`. Nếu đi từ đầu tới: `route[2] = route[1]` được `[A, B, B, _]`, rồi `route[3] = route[2]` được `[A, B, B, B]`: **mất điểm C**.
- **Xóa: dịch từ trước ra sau.** Xóa `A` khỏi `[A, B, C]`. Đúng: `route[0] = route[1]` được `[B, B, C]`, `route[1] = route[2]` được `[B, C, C]`, bỏ ô cuối thừa được `[B, C]`. Nếu đi từ sau ra trước: `route[1] = route[2]` được `[A, C, C]`, `route[0] = route[1]` được `[C, C, C]`: **mất điểm B**.

## 4. Chạy tay `rotate_route` trên 5 điểm mẫu với k = 3

Viết tắt: A = Kho Quận 1, B = Chợ Bến Thành, C = Nhà thờ Đức Bà, D = Landmark 81, E = Thảo Điền. Bắt đầu từ điểm thứ 3 nghĩa là C, D, E đi trước, A, B dời xuống cuối. Gọi m = k - 1 = 2 là số điểm phải dời xuống cuối.

| Bước | Thao tác | Lộ trình sau bước | Số lần đổi chỗ |
|---|---|---|---|
| Ban đầu | | `[A, B, C, D, E]` | |
| 1 | Đảo đoạn đầu `[0..1]` (A, B) | `[B, A, C, D, E]` | 1 |
| 2 | Đảo đoạn sau `[2..4]` (C, D, E) | `[B, A, E, D, C]` | 1 |
| 3 | Đảo cả lộ trình `[0..4]` | `[C, D, E, A, B]` | 2 |

Kết quả `[C, D, E, A, B]` = Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành, đúng yêu cầu. Tổng **4 lần đổi chỗ** (đã khớp với chương trình, `đổi chỗ 4 lần`).

**Vì sao ba lần đảo cho đúng kết quả?** Gọi đoạn đầu (m điểm) là X và đoạn sau là Y, lộ trình là `X Y` và ta muốn `Y X`. Đảo từng đoạn rồi đảo cả: `(X^R Y^R)^R`. Đảo một chuỗi ghép đảo thứ tự hai đoạn rồi đảo từng đoạn: `(X^R Y^R)^R = (Y^R)^R (X^R)^R = Y X`. Hai lần đảo cùng một đoạn trả về đoạn ban đầu, nên ba lần đảo cho đúng `Y X` mà không cần list thứ hai.

**Biên:** k = 1 thì m = 0, không có gì phải dời, trả về luôn (0 lần đổi chỗ). k = n thì m = n - 1: đảo đoạn đầu `[0..n-2]`, đoạn sau chỉ có một điểm (0 lần), rồi đảo cả, điểm cuối lên đầu.

**Số lần đổi chỗ theo n:** mỗi lần đảo đoạn có L điểm đổi chỗ ⌊L/2⌋ lần. Tổng là `⌊m/2⌋ + ⌊(n - m)/2⌋ + ⌊n/2⌋`, xấp xỉ **n** (ví dụ n = 200.000, k = 100.001 thì đúng 200.000 lần), nên thời gian **O(n)**.

**Bộ nhớ phụ so với cách cắt lát** (`route[k - 1:] + route[:k - 1]`), đo với n = 200.000, k = 100.001 (Python 3.13.18):

| Cách | Thời gian | Bộ nhớ phụ đỉnh |
|---|---|---|
| Ba lần đảo đoạn (tại chỗ) | 13,5 ms | 220 byte (**O(1)**) |
| Cắt lát | 2,8 ms | 3.200.000 byte (**O(n)**, khoảng 2n tham chiếu: hai lát cắt rồi list nối) |

Về thời gian, cắt lát thực tế **nhanh hơn** (khoảng 5 lần) vì nó chạy hoàn toàn bằng mã C của Python, còn ba lần đảo của mình là vòng lặp Python. Nhưng đề yêu cầu xoay **tại chỗ** cho lộ trình hàng trăm nghìn điểm: cách tại chỗ gần như không tốn thêm bộ nhớ (220 byte so với 3,2 MB, và 3,2 MB sẽ tăng thẳng theo n), phù hợp thiết bị yếu bộ nhớ. Cả hai đều O(n) thời gian. Con số thời gian là của máy mình, một lần đo, chỉ nên xem là xu hướng.

## 5. Độ phức tạp tổng hợp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `insert_stop` | O(n) xấu nhất; O(1) khi chèn cuối | O(1) |
| `remove_stop` | O(n) xấu nhất; O(1) khi xóa cuối | O(1) |
| `reverse_range` (đoạn L điểm) | O(L), ⌊L/2⌋ lần đổi chỗ | O(1) |
| `reverse_route` | O(n), ⌊n/2⌋ lần đổi chỗ | O(1) |
| `rotate_route` | O(n), khoảng n lần đổi chỗ | O(1) |

## 6. Kiểm tra bằng thực nghiệm

`kiem_tra.py` kiểm tra đủ vị trí chèn từ 1 đến n + 1 và xóa từ 1 đến n với n từ 0 đến 7 (đối chiếu với `list.insert` và `list.pop` của Python, chỉ dùng trong test), mọi k cho n từ 0 đến 8 với `rotate_route`, xoay 200.000 điểm dưới 2 giây với kết quả đúng, và mã nguồn năm hàm không chứa `insert(`, `pop(i)`, `.reverse(`, `[::-1]`, `reversed(` hay cắt lát. Mục cuối chạy `main.py` với chuỗi thao tác của màn hình mẫu trong đề, cả khi lộ trình rỗng.
