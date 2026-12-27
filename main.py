import sys


def parse_instances(data):
    values = list(map(int, data.split()))
    if not values:
        return []
    t = values[0]
    pos = 1
    instances = []
    for _ in range(t):
        universe_size, subset_count = values[pos], values[pos + 1]
        pos += 2
        masks = []
        for _ in range(subset_count):
            count = values[pos]
            pos += 1
            mask = 0
            for element in values[pos:pos + count]:
                if 1 <= element <= universe_size:
                    mask |= 1 << (element - 1)
            pos += count
            masks.append(mask)
        instances.append((universe_size, masks))
    return instances


def reduce_and_greedy(universe_size, masks):
    if universe_size == 0:
        return [], 0

    full_mask = (1 << universe_size) - 1
    unique = sorted({mask & full_mask for mask in masks if mask & full_mask},
                    key=lambda mask: (-mask.bit_count(), mask))
    reduced = []
    for mask in unique:
        if not any(mask & other == mask for other in reduced):
            reduced.append(mask)

    covered = 0
    chosen = 0
    remaining = reduced[:]
    while covered != full_mask:
        best = max(remaining, key=lambda mask: (mask & ~covered).bit_count(),
                   default=0)
        gain = (best & ~covered).bit_count()
        if not gain:
            return reduced, None
        covered |= best
        chosen += 1
        remaining.remove(best)

    return reduced, chosen


def minimum_cover(universe_size, masks):
    if universe_size == 0:
        return 0

    sets, best = reduce_and_greedy(universe_size, masks)
    if best is None:
        return -1

    full_mask = (1 << universe_size) - 1
    coverers = [[] for _ in range(universe_size)]
    for index, mask in enumerate(sets):
        bits = mask
        while bits:
            bit = bits & -bits
            coverers[bit.bit_length() - 1].append(index)
            bits ^= bit

    if any(not choices for choices in coverers):
        return -1

    seen_depth = {}

    def packing_bound(uncovered):
        elements = []
        bits = uncovered
        while bits:
            bit = bits & -bits
            element = bit.bit_length() - 1
            elements.append((len(coverers[element]), element))
            bits ^= bit
        elements.sort()

        used_sets = set()
        packed = 0
        for _, element in elements:
            choices = coverers[element]
            if all(index not in used_sets for index in choices):
                used_sets.update(choices)
                packed += 1
        return packed

    def search(covered, depth):
        nonlocal best
        if covered == full_mask:
            if depth < best:
                best = depth
            return
        if depth >= best:
            return

        previous = seen_depth.get(covered)
        if previous is not None and previous <= depth:
            return
        seen_depth[covered] = depth

        uncovered = full_mask ^ covered
        max_gain = max((mask & uncovered).bit_count() for mask in sets)
        simple_bound = (uncovered.bit_count() + max_gain - 1) // max_gain
        bound = max(simple_bound, packing_bound(uncovered))
        if depth + bound >= best:
            return

        bits = uncovered
        chosen_element = -1
        chosen_options = None
        fewest = len(sets) + 1
        while bits:
            bit = bits & -bits
            element = bit.bit_length() - 1
            options = coverers[element]
            if len(options) < fewest:
                fewest = len(options)
                chosen_element = element
                chosen_options = options
                if fewest == 1:
                    break
            bits ^= bit

        ordered = sorted(chosen_options,
                         key=lambda index: (sets[index] & uncovered).bit_count(),
                         reverse=True)
        for index in ordered:
            search(covered | sets[index], depth + 1)

    search(0, 0)
    return best


def main():
    instances = parse_instances(sys.stdin.buffer.read())
    answers = [str(minimum_cover(universe_size, masks))
               for universe_size, masks in instances]
    sys.stdout.write("\n".join(answers))
    if answers:
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
