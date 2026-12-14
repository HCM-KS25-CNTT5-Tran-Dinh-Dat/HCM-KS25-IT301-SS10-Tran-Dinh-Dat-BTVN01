"""Đo thời gian move_all_to_backup trước và sau khi sửa bằng timeit.

Chạy trong thư mục starter: python do_thoi_gian.py
Phần setup tạo hàng chờ nằm ngoài thời gian được đo.
"""
from collections import deque
from statistics import median
from timeit import repeat


def move_all_ai(waiting):
    """Bản AI ban đầu: sao chép sang list rồi pop(0) nhiều lần."""
    queue = list(waiting)
    moved = []
    while queue:
        moved.append(queue.pop(0))
    waiting.clear()
    return moved


def move_all_fixed(waiting):
    """Bản đã sửa: sao chép deque một lần rồi xóa hàng chờ."""
    moved = list(waiting)
    waiting.clear()
    return moved


def measure(function, codes, number=1, runs=5):
    """Trả về trung vị mili-giây; setup hàng chờ không tính vào thời gian."""
    samples = repeat(
        stmt="function(waiting)",
        setup="waiting = deque(codes)",
        globals={"function": function, "deque": deque, "codes": codes},
        number=number,
        repeat=runs,
    )
    return median(samples) * 1000 / number


def main():
    print("n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ")
    previous_ai = None
    previous_fixed = None

    for n in (25_000, 50_000, 100_000):
        codes = [f"HV{i % 10000:04d}" for i in range(n)]
        ai_ms = measure(move_all_ai, codes)
        fixed_ms = measure(move_all_fixed, codes)
        ai_ratio = "-" if previous_ai is None else f"{ai_ms / previous_ai:.2f}x"
        fixed_ratio = "-" if previous_fixed is None else f"{fixed_ms / previous_fixed:.2f}x"
        print(f"{n:,} | {ai_ms:.3f} | {ai_ratio} | {fixed_ms:.3f} | {fixed_ratio}")
        previous_ai = ai_ms
        previous_fixed = fixed_ms


if __name__ == "__main__":
    main()
