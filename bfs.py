def bfs(graph, queue, end_vertex, path=None, visited=None, parent=None):
    if visited is None:
        visited = set()
    if path is None:
        path = []
    if parent is None:
        parent = {}

    if not queue:
        return path

    vertex = queue.popleft()
    if vertex in visited:
        return bfs(graph, queue, end_vertex, path, visited, parent)

    visited.add(vertex)

    if vertex == end_vertex:
        cur = end_vertex
        while cur is not None:
            path.append(cur)
            cur = parent.get(cur)
        path.reverse()
        return path

    for n in graph.neighbors(vertex):
        if n not in visited and n not in parent:
            parent[n] = vertex
            queue.append(n)

    return bfs(graph, queue, end_vertex, path, visited, parent)
