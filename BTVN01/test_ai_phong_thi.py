"""Test do trợ lý AI viết kèm ai_phong_thi.py. Chạy: python -m pytest -q test_ai_phong_thi.py

Thêm test của em ở cuối tệp, tên bắt đầu bằng test_em_.
"""
from ai_phong_thi import move_all_to_backup, note, peek_next, waiting_position
from phong_thi import ExamRoom


def room_waiting(codes):
    room = ExamRoom(capacity=2, log_size=5)
    for code in codes:
        room.waiting.append(code)
    return room


def test_note_writes_line():
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    assert "SU_CO HV2001" in room.log
    assert "SU_CO HV2002" in room.log
    assert len(room.log) == 2


def test_peek_next():
    room = room_waiting(["HV2001", "HV2002"])
    assert peek_next(room) == "HV2001"
    assert len(room.waiting) == 2


def test_move_all_to_backup():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_waiting_position():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert waiting_position(room, "HV2001") == 1
    assert waiting_position(room, "HV2003") == 3
    assert waiting_position(room, "HV9999") is None


# Các test phản biện do sinh viên bổ sung (test_em_).
def test_em_note_keeps_newest_line_on_the_right_when_log_is_full():
    room = ExamRoom(capacity=2, log_size=2)
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    note(room, "SU_CO HV2003")
    # Dòng cũ nhất bị loại; thứ tự vẫn là cũ -> mới.
    assert list(room.log) == ["SU_CO HV2002", "SU_CO HV2003"]


def test_em_peek_next_on_empty_queue_returns_none():
    room = room_waiting([])
    assert peek_next(room) is None
    assert len(room.waiting) == 0


def test_em_move_all_to_backup_on_empty_queue():
    room = room_waiting([])
    assert move_all_to_backup(room) == []
    assert list(room.waiting) == []


def test_em_waiting_position_on_empty_and_long_queue():
    empty_room = room_waiting([])
    assert waiting_position(empty_room, "HV9999") is None

    codes = [f"HV{i:04d}" for i in range(10000)]
    room = room_waiting(codes)
    assert waiting_position(room, "HV9999") == 10000
    assert waiting_position(room, "HV9998") == 9999
    assert waiting_position(room, "HV9999X") is None


def test_em_peek_next_on_long_queue_does_not_remove_first_student():
    codes = [f"HV{i:04d}" for i in range(10000)]
    room = room_waiting(codes)
    assert peek_next(room) == "HV0000"
    assert len(room.waiting) == 10000


def test_em_move_all_to_backup_preserves_order_for_long_queue():
    codes = [f"HV{i:04d}" for i in range(10000)]
    room = room_waiting(codes)
    assert move_all_to_backup(room) == codes
    assert list(room.waiting) == []
