def dfs(graph, current_vertex, end_vertex, path=None, visited=None):
    if visited is None:
        visited = set()
    if path is None:
        path = []

    if current_vertex == end_vertex:
        return path

    visited.add(current_vertex)
    path.append(current_vertex)
    for sibling in graph[current_vertex]:
        if sibling not in visited:
            result = dfs(graph, sibling, end_vertex, path, visited)
            if result is not None:
                return result
    path.pop()
    return None
