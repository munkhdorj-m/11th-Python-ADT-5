import importlib

import pytest

import assignment


@pytest.fixture
def q():
    return importlib.reload(assignment)


SAMPLE = [
    [10, 1],
    [20, 2],
    [30, -1],
    [5, 0],
    [-1, 5],
    [-1, -1],
]


def build(q, nodes, first, empty):
    q.LinkedList = []
    for node in nodes:
        q.LinkedList.append([node[0], node[1]])
    q.FirstNode = first
    q.FirstEmpty = empty


def build_sample(q):
    build(q, SAMPLE, 3, 4)


def build_full(q):
    nodes = []
    for x in range(6):
        nodes.append([(x + 1) * 10, x + 1])
    nodes[5][1] = -1
    build(q, nodes, 0, -1)


def walk(q, start):
    indexes = []
    current = start
    steps = 0
    while current != -1 and steps < 20:
        indexes.append(current)
        current = q.LinkedList[current][1]
        steps = steps + 1
    return indexes


def data_in_list(q):
    values = []
    for index in walk(q, q.FirstNode):
        values.append(q.LinkedList[index][0])
    return values


def test1_initial_list(q):
    assert q.LinkedList == [
        [-1, 1],
        [-1, 2],
        [-1, 3],
        [-1, 4],
        [-1, 5],
        [-1, -1],
    ]
    assert q.FirstNode == -1
    assert q.FirstEmpty == 0


def test1_rows_are_separate(q):
    q.LinkedList[0][0] = 55
    assert q.LinkedList[1][0] == -1
    assert q.LinkedList[5][0] == -1


def test1_is_empty(q):
    assert q.IsEmpty() == True
    build_sample(q)
    assert q.IsEmpty() == False


def test1_is_full(q):
    assert q.IsFull() == False
    build_sample(q)
    assert q.IsFull() == False
    build_full(q)
    assert q.IsFull() == True


def test2_traverse(q):
    build_sample(q)
    assert q.Traverse() == [5, 10, 20, 30]


def test2_traverse_small(q):
    assert q.Traverse() == []
    build(q, [[-1, 2], [7, -1], [-1, -1]], 1, 0)
    assert q.Traverse() == [7]
    build_full(q)
    assert q.Traverse() == [10, 20, 30, 40, 50, 60]


def test2_traverse_keeps_list(q):
    build_sample(q)
    q.Traverse()
    q.Traverse()
    assert q.LinkedList == SAMPLE
    assert q.FirstNode == 3
    assert q.FirstEmpty == 4
    assert q.Traverse() == [5, 10, 20, 30]


@pytest.mark.parametrize("data, expected", [
    [5, 3],
    [10, 0],
    [20, 1],
    [30, 2],
    [99, -1],
    [-1, -1],
])
def test3_search(q, data, expected):
    build_sample(q)
    assert q.Search(data) == expected


def test3_search_empty(q):
    assert q.Search(10) == -1


def test3_count_nodes(q):
    assert q.CountNodes() == 0
    build_sample(q)
    assert q.CountNodes() == 4
    build_full(q)
    assert q.CountNodes() == 6


def test4_insert_front_empty(q):
    assert q.InsertFront(10) == True
    assert q.FirstNode == 0
    assert q.FirstEmpty == 1
    assert q.LinkedList[0] == [10, -1]
    assert q.InsertFront(20) == True
    assert q.FirstNode == 1
    assert q.FirstEmpty == 2
    assert q.LinkedList[1] == [20, 0]
    assert data_in_list(q) == [20, 10]


def test4_insert_front_sample(q):
    build_sample(q)
    assert q.InsertFront(1) == True
    assert q.LinkedList[4] == [1, 3]
    assert q.FirstNode == 4
    assert q.FirstEmpty == 5
    assert data_in_list(q) == [1, 5, 10, 20, 30]


def test4_insert_front_when_full(q):
    build_full(q)
    assert q.InsertFront(5) == False
    assert q.FirstNode == 0
    assert data_in_list(q) == [10, 20, 30, 40, 50, 60]


def test5_insert_end_empty(q):
    assert q.InsertEnd(10) == True
    assert q.FirstNode == 0
    assert q.FirstEmpty == 1
    assert q.LinkedList[0] == [10, -1]
    assert q.InsertEnd(20) == True
    assert q.LinkedList[0] == [10, 1]
    assert q.LinkedList[1] == [20, -1]
    assert data_in_list(q) == [10, 20]


def test5_insert_end_sample(q):
    build_sample(q)
    assert q.InsertEnd(40) == True
    assert q.LinkedList[4] == [40, -1]
    assert q.LinkedList[2] == [30, 4]
    assert q.FirstNode == 3
    assert q.FirstEmpty == 5
    assert data_in_list(q) == [5, 10, 20, 30, 40]


def test5_insert_end_when_full(q):
    build_full(q)
    assert q.InsertEnd(70) == False
    assert data_in_list(q) == [10, 20, 30, 40, 50, 60]
    q2 = importlib.reload(assignment)
    for x in [1, 2, 3, 4, 5, 6]:
        assert q2.InsertEnd(x) == True
    assert q2.InsertEnd(7) == False
    assert data_in_list(q2) == [1, 2, 3, 4, 5, 6]
