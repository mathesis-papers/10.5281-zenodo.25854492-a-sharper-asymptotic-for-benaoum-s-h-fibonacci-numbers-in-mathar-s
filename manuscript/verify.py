"""Exact finite checks for the recurrence and companion identities."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from math import comb, factorial, prod
from pathlib import Path


TABLE_SHA256 = '4c109f0c27ddc0e68be2e41a0028eee7bde04fb59c15d0f2d10b9a3874244581'


def binomial_sum(index, weights):
    return sum(comb(index - rank, rank) * weights[rank] for rank in range(index // 2 + 1))


def recurrence(values, parameter):
    for index in range(3, len(values)):
        residual = (2 * values[index] - 3 * values[index - 1]
                    + (5 - 2 * parameter - 2 * index) * values[index - 2]
                    + (2 * index + parameter - 4) * values[index - 3])
        if residual:
            raise ValueError(f'Nonzero recurrence residual at n={index}, r={parameter}')


def fraction_series(depth, order, diagonal, numerator, shift):
    tail = [0] * (order + 1)
    for height in range(depth, -1, -1):
        subtract = [0] * (order + 1)
        for degree, coefficient in diagonal(height):
            subtract[degree] = coefficient
        for degree in range(shift, order + 1):
            subtract[degree] += numerator(height) * tail[degree - shift]
        tail = [1]
        for degree in range(1, order + 1):
            tail.append(sum(subtract[step] * tail[degree - step]
                            for step in range(1, degree + 1)))
    return tail


def bareiss(matrix):
    size = len(matrix)
    previous = 1
    for pivot_index in range(size - 1):
        pivot = matrix[pivot_index][pivot_index]
        if not pivot:
            raise ValueError('Zero leading pivot in Hankel matrix')
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                value, remainder = divmod(
                    pivot * matrix[row][column] - matrix[row][pivot_index] * matrix[pivot_index][column],
                    previous,
                )
                if remainder:
                    raise ValueError('Nonintegral Bareiss update')
                matrix[row][column] = value
        previous = pivot
    return matrix[-1][-1]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('bfile', type=Path, help='Greubel’s OEIS A165433 table, b165433.txt')
    args = parser.parse_args()
    data = args.bfile.read_bytes()
    if sha256(data).hexdigest() != TABLE_SHA256:
        raise ValueError('The table differs from the cited snapshot')
    table = [tuple(map(int, line.split())) for line in data.decode('ascii').splitlines()
             if line.strip() and not line.lstrip().startswith('#')]
    weights = [factorial(2 * rank) // (factorial(rank) * 2**rank) for rank in range(401)]
    values = [binomial_sum(index, weights) for index in range(801)]
    if table != list(enumerate(values)):
        raise ValueError('A factorial sum differs from the published table')
    recurrence(values, 1)
    print('Factorial sum: 801 terms agree with the OEIS table (n=0..800).')
    print('Mathar recurrence: 798 zero residuals (n=3..800).')

    parameters = [Fraction(-4), Fraction(-2, 3), Fraction(0), Fraction(1, 2), Fraction(3)]
    for parameter in parameters:
        parameter_weights = [prod(2 * rank + parameter for rank in range(length))
                             for length in range(41)]
        recurrence([binomial_sum(index, parameter_weights) for index in range(81)], parameter)
    print('Parameterized recurrence: 390 zero residuals (n=3..80; r=-4,-2/3,0,1/2,3).')

    stieltjes = fraction_series(40, 40, lambda height: (), lambda height: height + 1, 1)
    if [binomial_sum(index, stieltjes) for index in range(81)] != values[:81]:
        raise ValueError('Stieltjes fraction coefficient mismatch')
    jacobi = fraction_series(40, 80, lambda height: ((1, 1), (2, 4 * height + 1)),
                             lambda height: (2 * height + 2) * (2 * height + 1), 4)
    if jacobi != values[:81]:
        raise ValueError('Contracted fraction coefficient mismatch')
    print('Both continued fractions: 81 coefficients agree (n=0..80).')

    for size in range(1, 13):
        matrix = [[values[row + column] for column in range(size)] for row in range(size)]
        if bareiss(matrix) != prod(factorial(index) for index in range(size)):
            raise ValueError(f'Hankel determinant mismatch at order {size}')
    print('Hankel determinants: orders 1..12 agree with the factorial products.')

    moments = [Fraction(1), Fraction(1, 4)]
    for j in range(1, 6):
        moments.append(moments[-1] / 4 + j * moments[-2] / 2)
    first = moments[0] / 2 + moments[3] / 3
    second = (3 * moments[0] / 8 - moments[1] / 2 + moments[3] / 6
              - moments[4] / 4 + moments[6] / 18)
    if (first, second) != (Fraction(121, 192), Fraction(16561, 73728)):
        raise ValueError('Gaussian moment coefficient mismatch')
    print(f'Gaussian moments through degree 6 give corrections {first} and {second}.')


if __name__ == '__main__':
    main()
