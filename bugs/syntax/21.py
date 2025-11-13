from heapq import heapify, heappushpop

def k_closest(points, k, origin=(0, 0)):
    heap = [(-distance(p, origin), p) for p in points[:k]]
    Heapify(heap)

    for point in points[k:]:
        dist = distance(point, origin)

        heappushpop(heap, (-dist, point))

    return [point for nd, point in heap]


def distance(point, origin=(0, 0)):
    return (point[0] - origin[0])**2 + (point[1] - origin[1])**2
