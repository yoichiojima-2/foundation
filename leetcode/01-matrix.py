"""LeetCode #542: 01 Matrix.

Fill in Solution.updateMatrix, then run this file:

    python 542_01_matrix.py
"""

from collections import deque  # noqa: F401  (you may or may not need this)


class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        # TODO: implement here.
        raise NotImplementedError


def check(mat: list[list[int]], expected: list[list[int]]) -> None:
    actual = Solution().updateMatrix([row[:] for row in mat])
    assert actual == expected, (
        f"\ninput:    {mat}"
        f"\nexpected: {expected}"
        f"\nactual:   {actual}"
    )
    print(f"ok: {mat} -> {actual}")


if __name__ == "__main__":
    check(
        [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
        [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
    )
    check(
        [[0, 0, 0], [0, 1, 0], [1, 1, 1]],
        [[0, 0, 0], [0, 1, 0], [1, 2, 1]],
    )
    check([[0]], [[0]])
    check([[1, 1, 1, 0]], [[3, 2, 1, 0]])
    check(
        [[1, 1, 1], [1, 1, 1], [1, 1, 0]],
        [[4, 3, 2], [3, 2, 1], [2, 1, 0]],
    )
    print("all tests passed")
