"""
TSP 环路：从第 1 个点出发，用 nearest unvisited（最近邻）启发式访问全部点后回到起点。
距离对称：d[i][j] == d[j][i]，索引 0..N-1 表示点 1..N。
"""

from __future__ import annotations

import math
import random


def nearest_neighbor_tour(dist: list[list[float]], start: int = 0) -> tuple[list[int], float]:
    """
    dist: N×N 对称距离矩阵，dist[i][j] 为点 i+1 到点 j+1 的距离。
    start: 起点下标（0 表示第 1 个点）。
    返回: (环路节点下标列表, 总长度)。以 start 开始并以 start 结束。
    """
    n = len(dist)
    if any(len(row) != n for row in dist):
        raise ValueError("dist 必须是方阵")

    unvisited = set(range(n))
    unvisited.remove(start)
    tour = [start]
    current = start
    total = 0.0

    while unvisited:
        nxt = min(unvisited, key=lambda j: dist[current][j])
        total += dist[current][nxt]
        tour.append(nxt)
        unvisited.remove(nxt)
        current = nxt

    total += dist[current][start]
    tour.append(start)

    return tour, total


def euclidean_dist_matrix(pts: list[tuple[float, float]]) -> list[list[float]]:
    n = len(pts)
    dist = [[0.0] * n for _ in range(n)]
    for i in range(n):
        xi, yi = pts[i]
        for j in range(i + 1, n):
            xj, yj = pts[j]
            d = math.hypot(xi - xj, yi - yj)
            dist[i][j] = d
            dist[j][i] = d
    return dist


def main() -> None:
    random.seed(42)
    n = 50

    pts = [(random.random(), random.random()) for _ in range(n)]
    dist = euclidean_dist_matrix(pts)

    tour, length = nearest_neighbor_tour(dist, start=0)

    labels = [i + 1 for i in tour]
    print("N =", n)
    print("起点：点 1")
    print("环路（点编号，首尾为 1）：")
    print(" -> ".join(map(str, labels)))
    print(f"总路径长度: {length:.6f}")


if __name__ == "__main__":
    main()
