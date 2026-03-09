import itertools

def calculate_distance(p1, p2):
    return ((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2) ** 0.5


n = int(input("Enter number of locations: "))
locations = []

for i in range(n):
    x = float(input(f"Enter x coordinate of location {i}: "))
    y = float(input(f"Enter y coordinate of location {i}: "))
    locations.append((x, y))

# Create distance matrix
distance_matrix = [[0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        distance_matrix[i][j] = round(
            calculate_distance(locations[i], locations[j]), 2
        )

output = ""
output += "LOCATIONS\n"

for i, loc in enumerate(locations):
    output += f"Location {i} : {loc}\n"

output += "\nDISTANCE MATRIX\n"

for row in distance_matrix:
    output += " ".join(f"{d:8}" for d in row) + "\n"

# Generate routes (TSP brute force)
cities = list(range(1, n))
routes = list(itertools.permutations(cities))

min_distance = float('inf')
best_route = None

output += "\nROUTES CONSIDERED\n"

for route in routes:
    total = 0
    prev = 0

    for city in route:
        total += distance_matrix[prev][city]
        prev = city

    total += distance_matrix[prev][0]

    output += f"Route: 0 -> {' -> '.join(map(str, route))} -> 0  Distance = {round(total,2)}\n"

    if total < min_distance:
        min_distance = total
        best_route = route

output += "\nSHORTEST ROUTE\n"
output += f"0 -> {' -> '.join(map(str, best_route))} -> 0\n"
output += f"Total Distance = {round(min_distance,2)}\n"

output += "\nTIME COMPLEXITY\n"
output += "O(n!) because all permutations of locations are checked.\n"

print(output)

with open("ride_sharing_route_output.txt", "w") as f:
    f.write(output)

print("Output saved to ride_sharing_route_output.txt")

