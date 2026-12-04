import heapq
import math

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


def dijkstra(graph, start, end):
    """Return the shortest path and a replayable list of algorithm steps."""
    distances = {node: math.inf for node in graph}
    previous = {node: None for node in graph}
    visited = set()
    steps = []
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        current_distance, current = heapq.heappop(queue)

        if current in visited or current_distance != distances[current]:
            continue

        visited.add(current)
        steps.append({
            "action": "visit",
            "node": current,
            "distances": {
                node: (None if math.isinf(value) else value)
                for node, value in distances.items()
            },
            "visited": sorted(visited),
        })

        if current == end:
            break

        for neighbor, weight in graph[current]:
            candidate = current_distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = current
                heapq.heappush(queue, (candidate, neighbor))
                steps.append({
                    "action": "update",
                    "from": current,
                    "to": neighbor,
                    "distance": candidate,
                    "distances": {
                        node: (None if math.isinf(value) else value)
                        for node, value in distances.items()
                    },
                    "visited": sorted(visited),
                })

    path = []
    if distances[end] != math.inf:
        current = end
        while current is not None:
            path.append(current)
            current = previous[current]
        path.reverse()

    return {
        "algorithm": "Dijkstra",
        "path": path,
        "distance": None if not path else distances[end],
        "steps": steps,
        "time_complexity": "O((V + E) log V)",
        "space_complexity": "O(V + E)",
    }


def validate_graph_payload(data):
    if not isinstance(data, dict):
        raise ValueError("Request body must be a JSON object.")

    graph = data.get("graph")
    start = data.get("start")
    end = data.get("end")

    if not isinstance(graph, dict) or not graph:
        raise ValueError("Graph must be a non-empty object.")

    if not all(isinstance(node, str) and node for node in graph):
        raise ValueError("Every node name must be a non-empty string.")

    if start not in graph or end not in graph:
        raise ValueError("Start and end nodes must exist in the graph.")

    for node, edges in graph.items():
        if not isinstance(edges, list):
            raise ValueError(f"Edges for node '{node}' must be a list.")

        for edge in edges:
            if not isinstance(edge, (list, tuple)) or len(edge) != 2:
                raise ValueError(f"Invalid edge format for node '{node}'.")

            neighbor, weight = edge
            if neighbor not in graph:
                raise ValueError(f"Edge points to unknown node '{neighbor}'.")

            if isinstance(weight, bool) or not isinstance(weight, (int, float)):
                raise ValueError("Edge weights must be numbers.")

            if not math.isfinite(weight) or weight < 0:
                raise ValueError("Edge weights must be finite and non-negative.")

    return graph, start, end


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/dijkstra", methods=["POST"])
def run_dijkstra():
    data = request.get_json(silent=True)
    try:
        graph, start, end = validate_graph_payload(data)
        return jsonify(dijkstra(graph, start, end))
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(debug=True)
