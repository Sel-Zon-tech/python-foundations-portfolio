"""Explore a fictional social network using sets, dictionaries, and BFS.

Portfolio adaptation of a first-year Python graph exercise. Uses JSON for
portable, human-readable persistence rather than untrusted pickle files.
"""
from collections import deque
import json


def add_person(graph, person):
    graph.setdefault(person, set())


def add_connection(graph, first, second):
    add_person(graph, first)
    add_person(graph, second)
    if first != second:
        graph[first].add(second)
        graph[second].add(first)


def potential_connections(person, graph):
    if person not in graph:
        return set()
    potential = set()
    for neighbor in graph[person]:
        potential.update(graph.get(neighbor, set()))
    return potential - graph[person] - {person}


def shortest_distance(source, target, graph):
    if source not in graph or target not in graph:
        return None
    queue = deque([(source, 0)])
    visited = {source}
    while queue:
        person, distance = queue.popleft()
        if person == target:
            return distance
        for neighbor in graph[person]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))
    return None


def save_graph(graph, filename):
    data = {person: sorted(connections) for person, connections in graph.items()}
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def load_graph(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            raw = json.load(file)
    except FileNotFoundError:
        return {}
    if not isinstance(raw, dict):
        raise ValueError("Expected a dictionary of people and connections.")
    graph = {}
    for person, connections in raw.items():
        if not isinstance(person, str) or not isinstance(connections, list):
            raise ValueError("Invalid graph format.")
        if not all(isinstance(name, str) for name in connections):
            raise ValueError("All connection names must be strings.")
        graph[person] = set(connections)
    return graph


def main():
    filename = input("Graph filename [graph.json]: ").strip() or "graph.json"
    try:
        graph = load_graph(filename)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"Unable to load graph: {error}")
        return

    while True:
        print("\n1) Add person")
        print("2) Add connection")
        print("3) Display network")
        print("4) Find friends of friends")
        print("5) Find shortest connection distance")
        print("E) Exit")
        choice = input("Choice: ").strip().lower()

        if choice == "1":
            add_person(graph, input("Name: ").strip())
            save_graph(graph, filename)
        elif choice == "2":
            first = input("First name: ").strip()
            second = input("Second name: ").strip()
            add_connection(graph, first, second)
            save_graph(graph, filename)
        elif choice == "3":
            for person in sorted(graph):
                print(f"{person}: {', '.join(sorted(graph[person]))}")
        elif choice == "4":
            name = input("Name: ").strip()
            print("Potential connections:", ", ".join(sorted(potential_connections(name, graph))) or "None")
        elif choice == "5":
            source = input("From: ").strip()
            target = input("To: ").strip()
            distance = shortest_distance(source, target, graph)
            print("No route found" if distance is None else f"Shortest distance: {distance} edge(s)")
        elif choice == "e":
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
