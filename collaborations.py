"""Lab 1 - Analisis de registros de colaboracion entre estudiantes."""

from itertools import combinations

collaborations = [
    ["s0001", "s0002", "s0003"],
    ["s0002", "s0003"],
    ["s0001", "s0004"],
    ["s0003", "s0004", "s0005"],
    ["s0001", "s0002"],
    ["s0005"],
]


def unique_students(records):
    """Task 2: conjunto de todos los estudiantes unicos."""
    students = set()
    for record in records:
        students.update(record)
    return students


def collaboration_frequency(records):
    """Task 3: cuantas veces colaboro junto cada par de estudiantes."""
    frequency = {}
    for record in records:
        for pair in combinations(sorted(set(record)), 2):
            frequency[pair] = frequency.get(pair, 0) + 1
    return frequency


if __name__ == "__main__":
    students = unique_students(collaborations)
    print("Unique students:", sorted(students))
    print("Total:", len(students))

    print("\nCollaboration frequency:")
    for pair, count in sorted(collaboration_frequency(collaborations).items()):
        print(f"  {pair}: {count}")
