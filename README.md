# Algorithm Design and Analysis

A Python practice repository for implementing classic algorithms and keeping coursework-style algorithm notes organized.

## Why I Built This

Strong software engineering interviews and CS coursework both require more than memorizing syntax. This repository is a public record of my algorithm practice, especially around implementation clarity, time complexity, and comparing different approaches to the same problem family.

At the moment, the repository mainly focuses on sorting algorithms and early lab/tutorial work. I am keeping the framing honest and will expand it as more topics are added.

## Features

- Python implementations of classic sorting algorithms.
- Organized lecture, lab, and tutorial folders.
- Separate files for algorithms such as bubble sort, insertion sort, selection sort, merge sort, quick sort, shell sort, radix sort, counting sort, bucket sort, Tim sort, and external sort.
- Coursework practice files for labs and tutorials.
- A structure that can grow into graph algorithms, dynamic programming, and complexity-analysis notes.

## Tech Stack

- **Language:** Python
- **Concepts:** Sorting algorithms, algorithm comparison, time complexity, implementation practice
- **Repository style:** Topic-based folders for lectures, labs, and tutorials

## Architecture / System Design

```text
Lectures/
  Sorting Algorithms/
    Bubble Sort.py
    Merge Sort.py
    Quick Sort.py
    ...

Labs/
  Lab_1/
    lab1.py

Tutorials/
  Tut_1/
    tut1.py
```

- **Lecture implementations:** Individual algorithm files make each technique easy to inspect and compare.
- **Lab/tutorial work:** Coursework practice is separated from lecture implementations.
- **Growth path:** Future topics can be added under new folders such as graphs, dynamic programming, greedy algorithms, and string matching.

## My Contributions

- Organized algorithm practice into lecture, lab, and tutorial sections.
- Implemented multiple sorting algorithms in Python.
- Kept the repository small and readable for ongoing study.
- Framed the README around current evidence instead of claiming topics that are not yet implemented.

## What I Learned

- How small implementation choices affect readability and complexity.
- Why comparing several algorithms in the same category helps build intuition about trade-offs.
- How to keep learning repositories organized so they remain useful during interview preparation.

## Screenshots / Demo

No screenshots are needed for this repository.

Evidence to add later:

- Complexity tables for each algorithm.
- Example input/output snippets.
- Benchmark results comparing algorithms on different input sizes.

## Setup

1. Clone the repository.

   ```bash
   git clone https://github.com/Jason421412/algorithm-design-and-analysis.git
   cd algorithm-design-and-analysis
   ```

2. Run any Python file directly.

   ```bash
   python "Lectures/Sorting Algorithms/Quick Sort.py"
   ```

Use Python 3.10+ for best compatibility.

## Future Improvements

- Add unit tests for each algorithm.
- Add complexity notes beside each implementation.
- Add graph algorithms such as BFS, DFS, Dijkstra, and minimum spanning tree algorithms.
- Add dynamic programming examples.
- Add string matching algorithms such as KMP and Rabin-Karp.
- Add benchmarking scripts and result tables.
