# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ........................................  Mã sinh viên: ................................

## 1. Kết quả phản biện từng hàm

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Nhật ký đã đầy (`log_size=2`), ghi liên tiếp 3 dòng | `test_em_note_keeps_newest_line_on_the_right_when_log_is_full` | **Fail**: thứ tự nhật ký bị đảo, dòng mới nhất nằm bên trái thay vì bên phải | **Sửa** | Đổi `room.log.appendleft(text)` thành `room.log.append(text)` để dòng mới được thêm bên phải, đúng thứ tự cũ → mới | **Pass**: `list(room.log) == ["SU_CO HV2002", "SU_CO HV2003"]` |
| `peek_next` | Hàng chờ rỗng; hàng chờ dài 10.000 người | `test_em_peek_next_on_empty_queue_returns_none`; `test_em_peek_next_on_long_queue_does_not_remove_first_student` | **Fail** ở hàng chờ rỗng với `IndexError`; trường hợp hàng dài trả đúng người đầu và không lấy người đó ra | **Sửa** | Trước khi truy cập `room.waiting[0]`, kiểm tra `if not room.waiting: return None` | **Pass**: hàng rỗng trả `None`; hàng dài trả `HV0000`, số người chờ vẫn là 10.000 |
| `move_all_to_backup` | Hàng chờ rỗng và hàng chờ dài 10.000 người; đo với n = 25.000, 50.000, 100.000 | `test_em_move_all_to_backup_on_empty_queue`; `test_em_move_all_to_backup_preserves_order_for_long_queue`; `do_thoi_gian.py` | Kết quả đúng ở test cơ bản, nhưng tốc độ kém khi n lớn vì lặp `list.pop(0)` | **Sửa** | Bỏ vòng lặp `pop(0)`. Dùng `moved = list(room.waiting)` rồi `room.waiting.clear()`; giữ nguyên thứ tự và xóa hàng chờ | **Pass**: trả đủ mã theo đúng thứ tự, hàng chờ rỗng; độ phức tạp giảm từ O(n²) xuống O(n) |
| `waiting_position` | Hàng chờ rỗng; tìm người ở gần cuối hàng 10.000 người và tìm mã không tồn tại | `test_em_waiting_position_on_empty_and_long_queue` | Không thấy lỗi: trả `None` khi không có mã; vị trí đếm từ 1 chính xác. Duyệt tuần tự nên O(n), phù hợp với yêu cầu tìm vị trí | **Giữ** | Không có dòng sai cần sửa; cách duyệt từng phần tử của deque là phù hợp | **Pass**: trả vị trí 10.000 và 9.999; mã không tồn tại trả `None` |

## 2. Bảng số đo `move_all_to_backup`

Đo bằng `python do_thoi_gian.py`. Tệp đo tạo sẵn deque trong phần `setup` nên thời gian tạo dữ liệu không tính vào thời gian của hàm. Mỗi số là trung vị của 5 lần đo; số đo thực tế có thể thay đổi theo máy.

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---:|---:|---:|---:|---:|
| 25 000 | 58.507 | – | 0.130 | – |
| 50 000 | 236.363 | 4.04x | 0.430 | 3.31x |
| 100 000 | 955.343 | 4.04x | 0.857 | 1.99x |

Nhận xét: Khi n tăng gấp đôi, bản AI mất khoảng 4 lần thời gian, phù hợp với `pop(0)` lặp n lần và độ phức tạp O(n²). Bản sửa nhanh hơn rõ rệt; số đo nhỏ nên tỉ lệ có thể dao động do sai số đo, nhưng cách làm chỉ duyệt/copy hàng chờ một lần nên có độ phức tạp O(n).

## 3. Kết quả kiểm thử cuối cùng

- `python -m pytest -q test_phong_thi.py`: **8 passed**.
- `python -m pytest -q test_ai_phong_thi.py`: **10 passed**.
- `python -m pytest -q`: **18 passed**.
- `python phong_thi.py`: kết quả đầu ra khớp ví dụ của đề.

## 4. Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai?

Các test ban đầu chưa kiểm tra hàng chờ rỗng của `peek_next`, chưa kiểm tra thứ tự nhật ký khi `log` đầy và chỉ dùng hàng chờ rất ngắn. Vì vậy chúng phát hiện được kết quả cơ bản nhưng bỏ sót lỗi biên và không phát hiện độ phức tạp O(n²) của `move_all_to_backup`.

## 5. Việc sử dụng AI

- **Câu lệnh:** “Hãy phân tích bốn hàm `note`, `peek_next`, `move_all_to_backup`, `waiting_position` theo đặc tả; chỉ ra trường hợp biên, độ phức tạp và cách sửa mà không thay đổi lớp `ExamRoom` hoặc chữ ký hàm.”
- **Chỗ không đồng ý và bằng chứng:** Không thể kết luận bốn hàm đúng chỉ vì 4 test có sẵn đều xanh. Test bổ sung cho thấy `note` đảo thứ tự nhật ký và `peek_next` gây `IndexError` khi hàng chờ rỗng. Đo `timeit` cho thấy `move_all_to_backup` bản cũ tăng khoảng 4 lần thời gian khi n tăng gấp đôi; vì vậy phải sửa cách lấy phần tử khỏi list. `waiting_position` được giữ lại vì test hàng chờ rỗng và 10.000 người đều cho kết quả đúng.
