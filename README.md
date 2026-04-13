# Treasure Hunt Robot — Search Strategies (DFS, BFS, A*)

## Problem Overview

We are given an `n x n` grid where:

One cell contains a **treasure (T)**
The robot starts at **(0, 0)** (marked as `S`)
The robot can only move **up, down, left, right**
It only knows:

  Its **current position**
  The **contents of the current cell**

The goal is to **find the treasure efficiently** using different search strategies.

---

## My Approach

Instead of relying on just one method, I implemented **three different search strategies** to explore how each behaves under the same constraints:

Depth-First Search (DFS)
Breadth-First Search (BFS)
A* Search (Heuristic-based)

This helped me understand not just *how to solve the problem*, but also *which approach is better in different scenarios*.

---

## 1. Depth-First Search (DFS)

### Idea:

Go as deep as possible in one direction before backtracking.

### How I implemented:

Used **recursion**
Maintained a `visited` set to avoid cycles
Explored all 4 directions from each cell

### When it works well:

When memory is limited
When treasure is deep along one path

### Limitations:

Does **not guarantee shortest path**
Can waste time exploring wrong directions

---

## 2. Breadth-First Search (BFS)

### Idea:

Explore all neighbors first, then move outward level by level.

### How I implemented:

Used a **queue (deque)**
Tracked visited nodes
Processed nodes in FIFO order

### Strengths:

Guarantees **shortest path to treasure**
More systematic exploration

### Limitations:

Uses **more memory**
Slower for large grids due to storing many nodes

---

## 3. A* Search (Optimized BFS)

### Idea:

Use a **heuristic (guess)** to move toward the treasure faster.

Formula used:

f(n) = g(n) + h(n)

Where:

`g(n)` = distance from start
`h(n)` = estimated distance to treasure (Manhattan distance)

### How I implemented:

Used a **priority queue (heapq)**
Calculated heuristic using:

  ```python
  abs(x - tx) + abs(y - ty)
  ```
Always expanded the most promising node first

### Strengths:

Faster than BFS in practice
Still finds **shortest path**

### Limitation:

Requires knowing (or estimating) the goal location
  In real robot scenarios, this may not always be possible

---

## Menu Design Choice

I implemented a **recursive menu system** to:

Let users try different algorithms in one run
Handle invalid inputs gracefully

However, I understand that:

> Recursion for menus is not ideal in production due to stack growth

A loop-based approach would be better for scalability.

---

## Tradeoffs Summary

| Algorithm | Shortest Path | Memory Usage | Speed       | Best Use Case               |
| --------- | ------------- | ------------ | ----------- | --------------------------- |
| DFS       | No          | Low        | Variable | Memory constraints          |
| BFS       | Yes         | High       | Medium   | Guaranteed shortest path    |
| A*        | Yes         | Medium    | Fast      | When heuristic is available |

---

## Key Insight

Even though A* is powerful, in this problem:

* The robot **does not know where the treasure is initially**
* So A* is only practical if we can **estimate or detect the goal**

This makes BFS a safer real-world choice for unknown environments.

---

## Sample Grid Used

```python
grid = [
    ["S", "R", "L"],
    ["W", "T", "R"],
    ["L", "W", "R"]
]
```

---

## 📸 Screenshots

### 🔍 DFS Traversal
![DFS](screenshots/DFS_output.png)

### 🚀 BFS Traversal
![BFS](screenshots/BFS_output.png)

### ⭐ A* Traversal
![A*](screenshots/Astar_output.png)


## What I Learned

* Different search algorithms behave very differently even on the same grid
* Tradeoffs (memory vs speed vs optimality) matter more than just correctness
* A* is powerful but depends heavily on **good heuristics**
* Clean code practices (like handling unused variables and input validation) are important

---

## Future Improvements

* Track and print the **actual path to treasure**
* Add **obstacles with weights**
* Simulate a **real robot with backtracking (unknown grid)**
* Convert into a **visual/grid-based UI**

---

## Final Thought

This problem is less about just "finding treasure" and more about understanding:

> *How different search strategies behave under constraints.*

That’s what makes it interesting 
