# AlgoViz — Dijkstra Algorithm Visualizer

AlgoViz is an interactive web application for building a weighted, undirected graph and exploring how Dijkstra's shortest-path algorithm finds a minimum-cost route.

It was developed as a Python/Flask internship project. The interface lets you add nodes and weighted edges, choose a start and destination, and replay the algorithm's recorded steps.

## Features

- Create a graph by adding named nodes and weighted edges
- Update an edge by entering the same pair with a new weight
- Choose start and destination nodes
- Calculate the shortest path using a min-priority queue
- Step through node visits and distance updates
- Play, pause, move forward, and move backward through the recorded steps
- View the final path, total distance, and number of recorded steps
- Handle disconnected graphs and invalid API payloads

## Technology

- Python 3
- Flask
- HTML, CSS, JavaScript
- SVG for graph rendering
- Dijkstra's algorithm with Python's `heapq`

## Run locally

1. Clone this repository.
2. Create and activate a virtual environment.
3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the Flask development server:

   ```bash
   python app.py
   ```

5. Open `http://127.0.0.1:5000` in your browser.

## How to use

1. Add at least two nodes.
2. Select two different nodes and enter a finite, non-negative edge weight.
3. Add more edges to build the graph.
4. Select the start and destination nodes.
5. Select **Run Dijkstra**, then use the playback controls to explore the algorithm.

Edges are undirected: adding A–B also creates B–A. Dijkstra's algorithm requires non-negative edge weights.

## API

### `POST /api/dijkstra`

Send a JSON object containing an adjacency list and two existing node names:

```json
{
  "graph": {
    "A": [["B", 4], ["C", 2]],
    "B": [["A", 4], ["C", 1]],
    "C": [["A", 2], ["B", 1]]
  },
  "start": "A",
  "end": "B"
}
```

The response includes the selected path, total distance, algorithm steps, and complexity. Invalid payloads return HTTP 400 with an `error` message. An unreachable destination returns an empty path and a `null` distance.

## Complexity

With a binary min-heap priority queue, the algorithm runs in **O((V + E) log V)** time and uses **O(V + E)** space for the graph and algorithm state, where V is the number of vertices and E is the number of edges.

## Project structure

```text
.
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   ├── app.js
│   └── style.css
└── README.md
```

## Notes

This project visualizes one algorithm: Dijkstra's shortest-path algorithm. The Flask development server is intended for local development, not production deployment.
