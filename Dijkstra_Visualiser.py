import matplotlib.pyplot as plt
import networkx as nx
import time

def dijkstra_visual(graph, start, end):
    
    nodes = list(graph.keys())
    visited = set()
    distance = {node: float('inf') for node in nodes}
    previous = {node: None for node in nodes}

    distance[start] = 0

    while nodes:
        current = min((node for node in nodes if node not in visited), key=lambda node: distance[node], default=None)
        if current is None:
            break
        visited.add(current)
        nodes.remove(current)

        draw_graph(graph, distance, visited, start, end, previous)

        if current == end:
            break

        for neighbor, weight in graph[current].items():
            if neighbor not in visited:
                new_dist = distance[current] + weight
                if new_dist < distance[neighbor]:
                    distance[neighbor] = new_dist
                    previous[neighbor] = current

    path = []
    node = end
    while node is not None:
        path.append(node)
        node = previous[node]
    path = path[::-1]

    draw_graph(graph, distance, visited, start, end, previous, path, final=True)
    print("Shortest Path:", path)
    print("Distance:", distance[end])

def draw_graph(graph, distance, visited, start, end, previous, path=[], final=False):
    G = nx.Graph()
    for node, edges in graph.items():
        for neighbor, weight in edges.items():
            G.add_edge(node, neighbor, weight=weight)

    pos = nx.spring_layout(G, seed=42)
    plt.clf()
    
    node_colors = []
    for node in G.nodes():
        if node == start:
            node_colors.append('green')
        elif node == end:
            node_colors.append('red')
        elif node in path:
            node_colors.append('yellow')
        elif node in visited:
            node_colors.append('lightblue')
        else:
            node_colors.append('white')

    nx.draw(G, pos, with_labels=True, node_color=node_colors, node_size=800, edge_color='gray')
    nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): d['weight'] for u, v, d in G.edges(data=True)})

    if final:
        plt.title("Dijkstra: Final Shortest Path")
    else:
        plt.title("Dijkstra: Step-by-step Visualization")
    plt.pause(1)

def interactive_graph_input():
    print("Welcome to Dijkstra Visualizer!")
    n = int(input("Enter number of nodes: "))
    nodes = [str(i) for i in range(n)]
    graph = {node: {} for node in nodes}

    print("Enter edges in format: node1 node2 weight (type 'done' when finished)")
    while True:
        inp = input()
        if inp.lower() == 'done':
            break
        try:
            u, v, w = inp.split()
            w = float(w)
            graph[u][v] = w
            graph[v][u] = w 
        except:
            print("Invalid input. Try again.")

    start = input("Enter start node: ")
    end = input("Enter end node: ")

    return graph, start, end

if __name__ == "__main__":
    plt.ion()
    graph, start, end = interactive_graph_input()
    dijkstra_visual(graph, start, end)
    plt.ioff()
    plt.show()
