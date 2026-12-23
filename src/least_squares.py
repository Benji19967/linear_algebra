import matplotlib.pyplot as plt
import numpy as np
from numpy.linalg import inv

NUM_POINTS_FOR_LINE = 100


def main():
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
