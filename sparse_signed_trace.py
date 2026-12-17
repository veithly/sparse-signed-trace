"""Exact signed trace comparison for a sparsely marked binary transfer word."""
from dataclasses import dataclass
from typing import Iterable, Tuple

Mat = Tuple[int, int, int, int]


@dataclass(frozen=True)
class TraceComparison:
    """Two signed traces and the nonnegative even/odd expansion weights."""

    positive_edge: int
    negative_edge: int
    even_weight: int
    odd_weight: int

    @property
    def difference(self) -> int:
        return self.positive_edge - self.negative_edge


def _wait(matrix: Mat, length: int) -> Mat:
    a, b, c, d = matrix
    return a + length * c, b + length * d, c, d


def _insert(waiting: Mat, replaced: Mat) -> Mat:
    a, b, c, d = waiting
    x, y, _, _ = replaced
    return a + x, b + y, c + x, d + y


def compare(length: int, marks: Iterable[int]) -> TraceComparison:
    """Compare signed traces of edge factors with a binary mark.

    For the edge a, factor i is [[a + mark_i, -1], [1, 0]], multiplied on the
    left. Mark positions must be strictly increasing integers in
    range(length). This function never iterates over unmarked positions.
    """
    if type(length) is not int or length < 0:
        raise ValueError("length must be a nonnegative integer")
    even = (1, 0, 0, 1)
    odd = (0, 0, 0, 0)
    cursor = 0
    for mark in marks:
        if type(mark) is not int or not cursor <= mark < length:
            raise ValueError("marks must be strictly increasing integers in range")
        gap = mark - cursor
        even, odd = _wait(even, gap), _wait(odd, gap)
        even, odd = _insert(_wait(even, 1), odd), _insert(_wait(odd, 1), even)
        cursor = mark + 1
    even, odd = _wait(even, length - cursor), _wait(odd, length - cursor)
    e = even[0] + even[3]
    o = odd[0] + odd[3]
    negative = o - e if length & 1 else e - o
    return TraceComparison(e + o, negative, e, o)
