from task5 import group_by_length


def test_varied():
    assert group_by_length(["cat", "a", "dog", "hello", "hi"]) == {
        3: ["cat", "dog"],
        1: ["a"],
        5: ["hello"],
        2: ["hi"],
    }


def test_same():
    assert group_by_length(["one", "two", "six"]) == {3: ["one", "two", "six"]}


def test_empty():
    assert group_by_length([]) == {}


def test_empty_strings():
    assert group_by_length(["", "a", "", "bb"]) == {0: ["", ""], 1: ["a"], 2: ["bb"]}