import ast
import importlib
import inspect
import textwrap

import pytest

import assignment


@pytest.fixture
def q():
    return importlib.reload(assignment)


def calls_in(function):
    tree = ast.parse(textwrap.dedent(inspect.getsource(function)))
    names = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                names.append(node.func.id)
            if isinstance(node.func, ast.Attribute):
                names.append("." + node.func.attr)
    return names


def check_no_list_methods(function):
    for name in calls_in(function):
        if name in [".append", ".pop", ".insert", ".remove", ".extend", ".clear"]:
            pytest.fail(
                function.__name__ + "() uses " + name + "(). "
                "Move HeadPointer / TailPointer and use Queue[...] instead."
            )


def build(q, items, head, tail, number):
    q.Queue = []
    for item in items:
        q.Queue.append(item)
    while len(q.Queue) < 5:
        q.Queue.append(-1)
    q.HeadPointer = head
    q.TailPointer = tail
    q.NumberItems = number


def state(q):
    return [q.HeadPointer, q.TailPointer, q.NumberItems]


def test1_initial_queue(q):
    assert q.Queue == [-1, -1, -1, -1, -1]
    assert q.HeadPointer == -1
    assert q.TailPointer == -1
    assert q.NumberItems == 0


def test1_is_empty(q):
    assert q.IsEmpty() == True
    build(q, [10, 20, 30], 0, 2, 3)
    assert q.IsEmpty() == False
    build(q, [60, 20, 30, 40, 50], 4, 0, 2)
    assert q.IsEmpty() == False


def test1_is_full(q):
    assert q.IsFull() == False
    build(q, [10, 20, 30, 40, 50], 0, 4, 5)
    assert q.IsFull() == True
    build(q, [60, 70, 30, 40, 50], 2, 1, 5)
    assert q.IsFull() == True
    build(q, [10, 20, 30, 40, 50], 2, 4, 3)
    assert q.IsFull() == False


def test2_enqueue(q):
    assert q.Enqueue(10) == True
    assert state(q) == [0, 0, 1]
    assert q.Queue[0] == 10
    assert q.Enqueue(20) == True
    assert state(q) == [0, 1, 2]
    assert q.Queue[1] == 20


def test2_enqueue_wraps(q):
    build(q, [10, 20, 30, 40, 50], 2, 4, 3)
    assert q.Enqueue(60) == True
    assert state(q) == [2, 0, 4]
    assert q.Queue == [60, 20, 30, 40, 50]
    assert q.Enqueue(70) == True
    assert state(q) == [2, 1, 5]
    assert q.Queue == [60, 70, 30, 40, 50]


def test2_enqueue_when_full(q):
    for x in [10, 20, 30, 40, 50]:
        assert q.Enqueue(x) == True
    assert q.Enqueue(99) == False
    assert state(q) == [0, 4, 5]
    assert q.Queue == [10, 20, 30, 40, 50]
    build(q, [60, 70, 30, 40, 50], 2, 1, 5)
    assert q.Enqueue(80) == False
    assert state(q) == [2, 1, 5]
    assert q.Queue == [60, 70, 30, 40, 50]


def test2_uses_pointers(q):
    check_no_list_methods(q.Enqueue)
    for x in range(8):
        q.Enqueue(x)
    assert len(q.Queue) == 5
    assert q.NumberItems == 5


def test3_dequeue(q):
    build(q, [10, 20, 30], 0, 2, 3)
    assert q.Dequeue() == 10
    assert state(q) == [1, 2, 2]
    assert q.Dequeue() == 20
    assert state(q) == [2, 2, 1]


def test3_dequeue_wraps(q):
    build(q, [60, 70, 30, 40, 50], 3, 1, 4)
    assert q.Dequeue() == 40
    assert state(q) == [4, 1, 3]
    assert q.Dequeue() == 50
    assert state(q) == [0, 1, 2]
    assert q.Dequeue() == 60
    assert state(q) == [1, 1, 1]


def test3_dequeue_last_item_resets(q):
    build(q, [10, 20, 30], 2, 2, 1)
    assert q.Dequeue() == 30
    assert state(q) == [-1, -1, 0]
    build(q, [10, 20, 30, 40, 50], 4, 4, 1)
    assert q.Dequeue() == 50
    assert state(q) == [-1, -1, 0]


def test3_dequeue_when_empty(q):
    assert q.Dequeue() == -1
    assert state(q) == [-1, -1, 0]
    check_no_list_methods(q.Dequeue)
    assert len(q.Queue) == 5


def test4_peek(q):
    assert q.Peek() == -1
    build(q, [60, 70, 30, 40, 50], 3, 1, 4)
    assert q.Peek() == 40
    assert q.Peek() == 40
    assert state(q) == [3, 1, 4]


def test4_show_queue(q):
    assert q.ShowQueue() == ""
    build(q, [10, 20, 30], 0, 2, 3)
    assert q.ShowQueue() == "10 20 30"
    build(q, [10, 20, 30, 40, 50], 2, 3, 2)
    assert q.ShowQueue() == "30 40"


def test4_show_queue_wraps(q):
    build(q, [60, 70, 30, 40, 50], 3, 1, 4)
    assert q.ShowQueue() == "40 50 60 70"
    assert state(q) == [3, 1, 4]
    build(q, [60, 70, 30, 40, 50], 2, 1, 5)
    assert q.ShowQueue() == "30 40 50 60 70"
    assert q.ShowQueue() == "30 40 50 60 70"


@pytest.mark.parametrize("songs, plays, expected", [
    [["A", "B", "C"], 5, ["A", "B", "C", "A", "B"]],
    [["A", "B", "C"], 2, ["A", "B"]],
    [["Solo"], 3, ["Solo", "Solo", "Solo"]],
    [[], 3, []],
    [["A", "B"], 0, []],
])
def test5_playlist(q, songs, plays, expected):
    assert q.Playlist(songs, plays) == expected


def test5_queue_full(q):
    songs = ["A", "B", "C", "D", "E", "F", "G"]
    assert q.Playlist(songs, 7) == ["A", "B", "C", "D", "E", "A", "B"]
    assert q.Playlist(songs, 12) == ["A", "B", "C", "D", "E", "A", "B", "C", "D", "E", "A", "B"]


def test5_starts_with_empty_queue(q):
    q.Enqueue("X")
    q.Enqueue("Y")
    assert q.Playlist(["A", "B"], 3) == ["A", "B", "A"]
    assert q.Playlist(["C"], 2) == ["C", "C"]


def test5_uses_the_queue(q):
    names = calls_in(q.Playlist)
    assert "Enqueue" in names, "Playlist() must call Enqueue()."
    assert "Dequeue" in names, "Playlist() must call Dequeue()."
    assert q.Playlist(["A", "B"], 4) == ["A", "B", "A", "B"]
