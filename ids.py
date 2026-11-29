def depth_limited_search(graph, node, goal, limit):
    if node == goal:
        return True

    if limit <= 0:
        return False

    for child in graph[node]:
        if depth_limited_search(graph, child, goal, limit - 1):
            return True

    return False


def iterative_deepening_search(graph, start, goal):
    depth = 0

    while True:
        print("Searching at depth:", depth)

        if depth_limited_search(graph, start, goal, depth):
            print("Goal found:", goal)
            return

        depth += 1


# Graph representation
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

start = 'A'
goal = 'G'

iterative_deepening_search(graph, start, goal)
