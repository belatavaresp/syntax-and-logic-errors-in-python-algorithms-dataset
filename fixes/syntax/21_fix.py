"""
Given a list of points, find the k closest to the origin.

Code error introduced by AI, changed Heapify() to heapify() in line 10 to fix the bug.
"""

from heapq import heapify, heappushpop
def k_closest(points, k, origin=(0, 0)):
    heap = [(-distance(p, origin), p) for p in points[:k]]
    heapify(heap)

    for point in points[k:]:
        dist = distance(point, origin)

        heappushpop(heap, (-dist, point))

    return [point for nd, point in heap]


def distance(point, origin=(0, 0)):
    return (point[0] - origin[0])**2 + (point[1] - origin[1])**2
