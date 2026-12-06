<div align="center">

# Python Foundations · Project Collection

**Learning Python by building small, practical command-line tools.**

Three curated projects from my first-year programming journey at Kristianstad University (HKR), Sweden.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Focus](https://img.shields.io/badge/Focus-Programming%20Fundamentals-455A64)
![Level](https://img.shields.io/badge/Level-First--Year%20Student-6F42C1)

</div>

---

## About this repository

I am a computer science student developing my skills in Python, problem-solving, algorithms, and data structures. This collection shows a progression from loops and arithmetic, through functions and file handling, to graph traversal.

The projects were **adapted for a portfolio** from exercises completed during the **DA110I Fundamental Programming course (Autumn 2026)**. The original practical examinations included six tasks each; this repository intentionally selects three representative projects, not all exam submissions.

## Featured projects

| Project | What it does | Concepts practiced |
| --- | --- | --- |
| 🛒 [Shopping List & Budget](projects/shopping-list-budget/main.py) | Keeps a shopping list and calculates total costs, quantities, and price statistics. | Loops, conditions, input validation, arithmetic, formatted output |
| ⏱️ [Lap-Time Records](projects/lap-time-records/main.py) | Records exercise lap times, saves and loads text records, and summarizes times. | Functions, lists, tuples, file I/O, descriptive statistics |
| 🔗 [Social Graph Explorer](projects/social-graph-explorer/main.py) | Models fictional people and connections, finds friends of friends, and calculates shortest connection distance. | Dictionaries, sets, graph traversal, breadth-first search, JSON |

## Running the projects

**Requirements:** Python 3, no third-party packages.

Clone the repository and run any of the scripts:

```bash
git clone https://github.com/Sel-Zon-tech/python-records-manager.git
cd python-records-manager
python projects/shopping-list-budget/main.py
python projects/lap-time-records/main.py
python projects/social-graph-explorer/main.py
```

On some systems you may need to use `python3` instead of `python`.

The applications use a **text-based menu** in your terminal. The lap-time app reads and writes pairs of lines (identifier, time in minutes) in a text file. The graph app saves a network as JSON.

## What I learned

- Breaking larger tasks into small reusable functions
- Working with text files and structured data
- Using Python lists, tuples, sets, and dictionaries appropriately
- Calculating statistics from recorded data
- Exploring relationships using graph algorithms
- Improving usability through clear menus and basic validation

## A note about the original assignments

These are **portfolio versions**, not verbatim exam submissions. The code and interface have been selectively cleaned up and adjusted for readability, portability, and safer handling of data. The graph explorer uses JSON instead of pickle for its portfolio version. The source material is based on course exercises; this repository does not represent commercial software or a production-ready application.

## Next steps

I plan to strengthen these projects with automated tests, clearer error handling, and more structured program organization as my programming knowledge grows.

---

<sub>Built during my first-year programming studies · Python · 2026</sub>
