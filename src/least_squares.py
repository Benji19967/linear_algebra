import matplotlib.pyplot as plt
import numpy as np
from numpy.linalg import inv

NUM_POINTS_FOR_LINE = 100


def main():
    """
    Least squares solution for points (1, 6), (2, 0), (3, 0).

    Projecting b onto the column space of A. `A@x_hat` gives the least
    squares projection, i.e. the projection onto the column space of A
    that is closest to b.

    We know that all columns of A are orthogonal to `b - A@x_hat`, so
    `A.T @ (b - A@x_hat) = 0`; thus famously: `A.T@A@x_hat = A.T@b`
    and we have `x_hat = inv(A.T @ A) @ A.T @ b`

    `A.T @ A` is symmetric. It is also invertible since the columns
    of A are independent.
    """
    A = np.array(
        [
            [1, 1],
            [1, 2],
            [1, 3],
        ]
    )
    b = np.array([6, 0, 0])

    x_hat = inv(A.T @ A) @ A.T @ b

    # y = C + Dx (equation for a line)
    C = x_hat[0]
    D = x_hat[1]

    xs = np.linspace(1, 3, NUM_POINTS_FOR_LINE)
    ys = list(map(lambda x: C + D * x, xs))

    plt.scatter(xs, ys)
    plt.scatter([1, 2, 3], [6, 0, 0])
    plt.show()


if __name__ == "__main__":
    main()
