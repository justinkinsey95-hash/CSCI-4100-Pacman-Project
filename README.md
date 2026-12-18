# Pacman Search Algorithms – CSCI 4100

## Project Overview

This project uses Project 1 from the Berkeley AI Pacman projects to demonstrate four search algorithms covered in CSCI 4100: Depth-First Search (DFS), Breadth-First Search (BFS), Uniform Cost Search (UCS), and A* Search.

## Running the Project

Python 3 is required to run this project. Open a terminal in the project directory containing `pacman.py` and enter one of the commands below.

## Understanding the Visualization

When running each algorithm, a Pacman maze will appear on the screen. The red shaded squares represent the states expanded during the search. Brighter red squares represent states expanded earlier, while darker red squares represent states expanded later.

The shaded areas do not necessarily represent the final path. Once the search is complete, Pacman follows the path returned by the algorithm to reach the goal.

The terminal output also displays the total path cost, execution time, and number of search nodes expanded. These values can be used to compare the performance of each algorithm.

## Search Algorithms

### Depth-First Search (DFS)

DFS uses a stack to explore paths as deeply as possible before backtracking.

```bash
python pacman.py -l mediumMaze -p SearchAgent -a fn=dfs
```

### Breadth-First Search (BFS)

BFS uses a queue to explore the maze level by level and finds the shortest path when all movements have equal costs.

```bash
python pacman.py -l mediumMaze -p SearchAgent -a fn=bfs
```

### Uniform Cost Search (UCS)

UCS uses a priority queue to expand states with the lowest accumulated path cost.

```bash
python pacman.py -l mediumMaze -p SearchAgent -a fn=ucs
```

### A* Search

A* uses a priority queue and the Manhattan distance heuristic to guide its search toward the goal.

```bash
python pacman.py -l mediumMaze -p SearchAgent -a fn=astar,heuristic=manhattanHeuristic
```

## Testing

The provided Berkeley AI autograder can be used to test the implemented search algorithms.

```bash
python autograder.py
```

## Attribution

The original Pacman project and framework were developed by Berkeley AI. The search algorithm implementations were completed as part of CSCI 4450 and are being analyzed for CSCI 4100.
