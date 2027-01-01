"""Finite exploratory screen for binary local rules; no theorem claims."""
from itertools import product


def marker(left, right):
    radius = max(len(left), len(right))
    left_pad = (0,) * (radius - len(left)) + tuple(left)
    right_pad = tuple(right) + (0,) * (radius - len(right))

    def local(xs):
        hit = (tuple(xs[:radius]) == left_pad and
               tuple(xs[radius+1:]) == right_pad)
        return xs[radius] ^ int(hit)
    return radius, local


def compose(first, second):
    r, f = first
    s, g = second
    radius = r + s

    def local(xs):
        middle = [f(xs[k+s:k+s+2*r+1]) for k in range(-s, s+1)]
        return g(middle)
    return radius, local


def periodic_injective(radius, local, n):
    images = set()
    for word in product((0, 1), repeat=n):
        extended = tuple(word[j % n] for j in range(-radius, n+radius))
        image = tuple(local(extended[i:i+2*radius+1]) for i in range(n))
        if image in images:
            return False
        images.add(image)
    return True


def coordinate_permutive(radius, local, coordinate):
    width = 2*radius+1
    other = [j for j in range(width) if j != coordinate]
    for values in product((0, 1), repeat=width-1):
        xs = [None] * width
        for j, value in zip(other, values):
            xs[j] = value
        xs[coordinate] = 0
        y0 = local(xs)
        xs[coordinate] = 1
        if y0 == local(xs):
            return False
    return True


def main():
    radius_one_survivors = []
    for table in range(256):
        local = lambda xs, table=table: (table >> ((xs[0] << 2) | (xs[1] << 1) | xs[2])) & 1
        if all(periodic_injective(1, local, n) for n in range(1, 9)):
            radius_one_survivors.append((table, [i for i in range(3)
                                                 if coordinate_permutive(1, local, i)]))

    generators = []
    for la in range(1, 3):
        for lb in range(1, 3):
            for left in product((0, 1), repeat=la):
                for right in product((0, 1), repeat=lb):
                    item = marker(left, right)
                    if all(periodic_injective(item[0], item[1], n) for n in range(1, 9)):
                        generators.append((left, right, item))

    tested = 0
    nonpermutive = []
    for left1, right1, f in generators:
        for left2, right2, g in generators:
            result = compose(f, g)
            radius, local = result
            if radius > 4:
                continue
            tested += 1
            if not any(coordinate_permutive(radius, local, i)
                       for i in range(2*radius+1)):
                nonpermutive.append((left1, right1, left2, right2, radius))
    print('radius-1 rule-table survivors for periodic lengths 1..8:', radius_one_survivors)
    print('marker patterns screened (left/right lengths 1..2):', len(generators))
    print('ordered composition pairs checked (sum-radius <= 4):', tested)
    print('composition pairs with no permutive coordinate:', nonpermutive[:10])

if __name__ == '__main__':
    main()
