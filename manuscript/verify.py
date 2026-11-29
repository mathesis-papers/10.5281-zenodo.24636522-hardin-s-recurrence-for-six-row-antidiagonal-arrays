from itertools import product


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def hankel_certificate(vectors):
    prime = 101
    residues = tuple((sum(vector) + 6) % prime for vector in vectors[6:25])
    require(residues == (73, 41, 30, 34, 57, 74, 2, 47, 60, 54,
                         2, 64, 13, 87, 77, 92, 4, 82, 51), 'Hankel data at widths 7 through 25')
    matrix = [[residues[row + col] for col in range(10)] for row in range(10)]
    pivots = []
    swaps = []
    determinant = 1
    for col in range(10):
        pivot_row = next((row for row in range(col, 10) if matrix[row][col]), None)
        require(pivot_row is not None, f'Hankel pivot in column {col}')
        if pivot_row != col:
            matrix[col], matrix[pivot_row] = matrix[pivot_row], matrix[col]
            determinant = -determinant
            swaps.append((col, pivot_row))
        pivot = matrix[col][col]
        pivots.append(pivot)
        determinant = determinant * pivot % prime
        inverse = pow(pivot, -1, prime)
        for row in range(col + 1, 10):
            multiplier = matrix[row][col] * inverse % prime
            for entry in range(col, 10):
                matrix[row][entry] = (matrix[row][entry] - multiplier * matrix[col][entry]) % prime
    require(pivots == [73, 72, 89, 18, 18, 32, 91, 68, 21, 58], 'Hankel pivot sequence')
    require(swaps == [(3, 4)], 'Hankel row swap')
    require(determinant == 35, 'Hankel determinant modulo 101')
    return determinant


def main():
    labels = frozenset(range(3))
    columns = tuple(product(range(3), repeat=6))
    indices = {column: index for index, column in enumerate(columns)}
    successors = []
    for column in columns:
        choices = [labels.difference(column[row:row + 2]) for row in range(6)]
        successors.append(tuple(indices[next_column] for next_column in product(*choices)))
    vectors = [[1] * len(columns)]
    for step in range(1, 25):
        previous = vectors[step - 1]
        vectors.append([sum(previous[index] for index in row) for row in successors])
    pair_lags = (31, -313, 1321, -1611, -6132, 27761, -48692, 44852, -21344, 4128)
    three_color_lags = (30, -283, 1038, -573, -6705, 21056, -27636, 17216, -4128)
    literal_lags = (
        1984, -1282048, 346292224, -27028094976, -6584184864768,
        1907721393668096, -214149680718675968, 12624715655426342912,
        -384499321786383466496, 4759259971017064316928,
    )
    require(sum(pair_lags) == 1, 'constant correction')
    require(tuple(coef * 64**lag for lag, coef in enumerate(pair_lags, 1)) == literal_lags,
            'coefficient scaling')
    for index, column in enumerate(columns):
        expected = sum(coef * vectors[16 - lag][index] for lag, coef in enumerate(pair_lags, 1))
        require(vectors[16][index] == expected, f'vector residual at column {column}')
    boundary = sum(vectors[15]) - sum(
        coef * sum(vectors[15 - lag]) for lag, coef in enumerate(pair_lags, 1)
    )
    require(boundary == -1664395776, 'scalar residual at width 16')
    require(boundary * 64**16 == 48 * -2747229563103814650794428246033170432,
            'literal residual at width 16')
    factor_lags = ((1 + three_color_lags[0],)
                   + tuple(right - left for left, right in zip(three_color_lags, three_color_lags[1:]))
                   + (-three_color_lags[-1],))
    require(factor_lags == pair_lags, 'three-color polynomial times the first difference')
    for index, column in enumerate(columns):
        expected = sum(coef * vectors[15 - lag][index]
                       for lag, coef in enumerate(three_color_lags, 1))
        require(vectors[15][index] == expected, f'three-color vector residual at column {column}')
    at_fifteen = sum(vectors[14]) - sum(coef * sum(vectors[14 - lag])
                                       for lag, coef in enumerate(three_color_lags, 1))
    require(at_fifteen == 1664395776, 'three-color residual at width 15')
    determinant = hankel_certificate(vectors)
    print(f'Transfer identity: {len(columns)} zero residuals at power 16.')
    print('All ten coefficient scalings hold; pair coefficients sum to 1.')
    print(f'Pair-count recurrence residual at width 16: {boundary}.')
    print(f'Hankel determinant at starting width 7 modulo 101: {determinant}.')
    print(f'Three-color transfer: {len(columns)} zero residuals at power 15; '
          f'count recurrence residual at width 15: {at_fifteen}.')


if __name__ == '__main__':
    main()
