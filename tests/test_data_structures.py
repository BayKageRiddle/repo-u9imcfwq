"""Tests for data_structures module."""

import pytest

from src.data_structures import Stack, Queue, LinkedList


class TestStack:
    def test_new_stack_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        assert s.size() == 0
        assert len(s) == 0

    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push("a")
        s.push("b")
        assert s.peek() == "b"
        assert s.size() == 2  # peek doesn't remove

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.pop()

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.peek()

    def test_size_tracking(self):
        s = Stack()
        assert s.size() == 0
        s.push(1)
        assert s.size() == 1
        s.push(2)
        assert s.size() == 2
        s.pop()
        assert s.size() == 1

    def test_clear(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.clear()
        assert s.is_empty() is True
        assert s.size() == 0

    def test_repr(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert repr(s) == "Stack([1, 2])"

    def test_mixed_types(self):
        s = Stack()
        s.push(1)
        s.push("hello")
        s.push([1, 2])
        assert s.pop() == [1, 2]
        assert s.pop() == "hello"
        assert s.pop() == 1


class TestQueue:
    def test_new_queue_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        assert q.size() == 0
        assert len(q) == 0

    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.dequeue() == 1
        assert q.dequeue() == 2
        assert q.dequeue() == 3

    def test_front(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.front() == "a"
        assert q.size() == 2  # front doesn't remove

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.front()

    def test_size_tracking(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.size() == 2
        q.dequeue()
        assert q.size() == 1

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.clear()
        assert q.is_empty() is True

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert repr(q) == "Queue([1, 2])"

    def test_fifo_order(self):
        q = Queue()
        for i in range(10):
            q.enqueue(i)
        for i in range(10):
            assert q.dequeue() == i


class TestLinkedList:
    def test_new_list_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        assert ll.size() == 0
        assert len(ll) == 0
        assert ll.to_list() == []

    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]
        assert ll.size() == 3

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        ll.prepend(3)
        assert ll.to_list() == [3, 2, 1]
        assert ll.size() == 3

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(1) is True
        assert ll.to_list() == [2, 3]
        assert ll.size() == 2

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(2) is True
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(3) is True
        assert ll.to_list() == [1, 2]

    def test_delete_not_found(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.delete(99) is False
        assert ll.to_list() == [1]

    def test_delete_from_empty(self):
        ll = LinkedList()
        assert ll.delete(1) is False

    def test_find_existing(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        ll.append(30)
        node = ll.find(20)
        assert node is not None
        assert node.data == 20

    def test_find_not_existing(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.find(99) is None

    def test_reverse(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.reverse()
        assert ll.to_list() == [3, 2, 1]

    def test_reverse_single(self):
        ll = LinkedList()
        ll.append(1)
        ll.reverse()
        assert ll.to_list() == [1]

    def test_reverse_empty(self):
        ll = LinkedList()
        ll.reverse()
        assert ll.to_list() == []

    def test_iter(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert list(ll) == [1, 2, 3]

    def test_repr(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"

    def test_prepend_and_append_mixed(self):
        ll = LinkedList()
        ll.append(2)
        ll.prepend(1)
        ll.append(3)
        ll.prepend(0)
        assert ll.to_list() == [0, 1, 2, 3]
