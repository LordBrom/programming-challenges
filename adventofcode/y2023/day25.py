from math import prod
from random import choice
import sys
import networkx as nx

# default: 1000
sys.setrecursionlimit(3000)

def find_wire(wires, start, find, ignore_links=[]):
    queue = [start]

    visited = []

    while len(queue):
        current = queue.pop(0)

        if current == find:
            return True, visited

        if current in visited:
            continue
        visited.append(current)

        for connection in wires[current]:
            if (connection, current) in ignore_links or (current, connection) in ignore_links:
                continue
            queue.append(connection)

    return False, visited

def follow_wire(wires, current, end, path=[]):
    if current == end:
        return path

    best = []
    for connection in wires[current]:
        if connection in path:
            continue

        path_copy = path.copy()
        path_copy.append(connection)

        check = follow_wire(wires, connection, end, path_copy)
        if len(best) == 0 or len(check) < len(best):
            best = check

    return best


def part1(data, test=False) -> str:
    graph = nx.Graph()

    for line in data:
        name, connections = line.split(": ")
        for con in connections.split(" "):
            graph.add_edge(name, con)

    graph.remove_edges_from(nx.minimum_edge_cut(graph))

    return str(prod(len(c) for c in nx.connected_components(graph)))




    wires = {}
    links = []
    for line in data:
        name, connections = line.split(": ")
        if not name in wires:
            wires[name] = set()
        for con in connections.split(" "):
            if not con in wires:
                wires[con] = set()
            wires[con].add(name)
            wires[name].add(con)

            if not (con, name) in links and not (name, con) in links:
                links.append((name, con))

    checks = []
    picked = []
    count = {}
    for _ in range(10):
        node1 = choice(list(wires.keys()))
        node2 = node1
        while node2 == node1:
            node2 = choice(list(wires.keys()))

        print(node1, node2)
        visited = follow_wire(wires, node1, node2, [])
        for node in visited:
            if not node in count:
                count[node] = 0

    return ''






    for i,l_i in enumerate(links):
        for j,l_j in enumerate(links):
            if j <= i:
                continue
            for k,l_k in enumerate(links):
                if k <= j:
                    continue
                check, visited = find_wire(wires, l_i[0], l_i[1], (l_i, l_j, l_k))
                if not check:
                    return str(len(visited) * abs(len(wires) - len(visited)))



    return str("not implemented")


def part2(data, test=False) -> str:
    return str("Merry Christmas!")
