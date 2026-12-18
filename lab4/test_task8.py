from task8 import flatten_list


def test_flat():
    assert flatten_list([1, 2, 3]) == [1, 2, 3]


def test_nested():
    assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]


def test_empty_sublists():
    assert flatten_list([[], [1, [], [2]], []]) == [1, 2]


def test_empty():
    assert flatten_list([]) == []