import pytest
from zero_one_matrix.solution import Solution


@pytest.mark.parametrize(
    "mat, expected",
    [
        (
            [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
            [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
        ),
        (
            [[0, 0, 0], [0, 1, 0], [1, 1, 1]],
            [[0, 0, 0], [0, 1, 0], [1, 2, 1]],
        ),
        ([[0]], [[0]]),
        ([[1, 1, 1, 0]], [[3, 2, 1, 0]]),
        (
            [[1, 1, 1], [1, 1, 1], [1, 1, 0]],
            [[4, 3, 2], [3, 2, 1], [2, 1, 0]],
        ),
    ],
)
def test_update_matrix(mat, expected):
    assert Solution().updateMatrix([row[:] for row in mat]) == expected
