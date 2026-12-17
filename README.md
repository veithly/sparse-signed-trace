# Sparse signed trace

Compare the two signed traces of a binary-marked transfer word without
materializing its unmarked positions. For each edge value a = 2 or a = -2,
letter b acts by left multiplication with [[a+b, -1], [1, 0]]. Marks
are the strictly increasing zero-based positions where b = 1.

    >>> from sparse_signed_trace import compare
    >>> compare(10, [2, 5])
    TraceComparison(positive_edge=43, negative_edge=3, even_weight=23, odd_weight=20)
    >>> compare(10, [2, 5]).difference
    40

Conjugation yields a unit shear plus a rank-one term at each mark. The routine
keeps the even and odd replacement counts in separate nonnegative integer
matrix accumulators. A run of length g is handled by one unit-shear update;
the number of arithmetic operations is linear in the number of marks, though
large integer arithmetic is not constant time. All outputs are exact. There
is no division, floating point, or dependence on the total length except via
the gap values. Python 3.9+, standard library only. MIT licensed.

Run python -B -m unittest -q and python -B -m doctest README.md.
