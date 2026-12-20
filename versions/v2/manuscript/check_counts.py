"""Count extensions of the prescribed window orders for 1 through 8 windows."""

from functools import cache
from math import comb


def count_packings(windows, pattern=(1, 3, 5, 2, 8, 9, 4, 6, 7)):
    d = len(pattern) - 3
    size = d * windows + 3
    by_rank = sorted(range(len(pattern)), key=pattern.__getitem__)
    predecessors = [0] * size
    for window in range(windows):
        for before, after in zip(by_rank, by_rank[1:]):
            predecessors[after + d * window] |= 1 << (before + d * window)
    bits = tuple(1 << label for label in range(size))
    full = (1 << size) - 1

    @cache
    def extensions(placed):
        if placed == full:
            return 1
        return sum(
            extensions(placed | bit)
            for bit, required in zip(bits, predecessors)
            if not placed & bit and placed & required == required
        )

    result = extensions(0)
    extensions.cache_clear()
    return result


def family(u, v, t):
    d = u + v + t + 3
    prefix = [1, u + 2, u + v + 4]
    suffix = [u + v + 3, u + v + 5, u + v + 6]
    middle = sorted(set(range(1, d + 4)) - set(prefix + suffix))
    return prefix + middle + suffix


def check_family():
    for u in range(4):
        for v in range(4):
            for t in range(4):
                pattern = family(u, v, t)
                d = len(pattern) - 3
                expected = 1
                for j in range(1, 6):
                    if j == 2:
                        expected *= (u + 1) * comb(2*t + 2, t)
                    elif j >= 3:
                        n = (j - 2)*d + t + 1 - u
                        expected *= comb(n+t+u+2, t+1) - comb(n+t+1, t+1)
                    if count_packings(j, pattern) != expected:
                        raise ValueError((u, v, t, j))


def main():
    check_family()
    previous = None
    print("windows,positions,packings,successive_factor")
    for windows in range(1, 9):
        actual = count_packings(windows)
        if windows <= 2:
            expected = (1, 30)[windows - 1]
        else:
            offset = windows - 3
            factor = 121 + 168 * offset + 72 * comb(offset, 2)
            if factor != (6 * windows - 7) ** 2:
                raise ValueError(f"factor mismatch at {windows} windows")
            expected = previous * factor
        if actual != expected:
            raise ValueError(f"packing count mismatch at {windows} windows")
        ratio = "" if previous is None else actual // previous
        print(f"{windows},{6 * windows + 3},{actual},{ratio}")
        previous = actual


if __name__ == "__main__":
    main()
