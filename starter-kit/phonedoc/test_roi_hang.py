"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("M1")
    q.enqueue("M2")
    q.enqueue("M3")

    assert q.roi_hang("M3") is True
    assert q._size == 2
    assert q.tail.next is None

    q.enqueue("M4")
    assert q._size == 3
    assert q.dequeue() == "M1"
    assert q.dequeue() == "M2"
    assert q.dequeue() == "M4"
    assert q._size == 0
    assert q.head is None


def test_roi_may_dau_hang():
    q = LinkedQueue()
    q.enqueue("M1")
    q.enqueue("M2")

    assert q.roi_hang("M1") is True
    assert q._size == 1
    assert q.head is q.tail
    assert q.dequeue() == "M2"
    assert q._size == 0
    assert q.head is None
