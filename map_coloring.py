regions = ['A', 'B', 'C', 'D']

neighbors = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D'],
    'D': ['B', 'C']
}

colors = ['Red', 'Green', 'Blue']

solution = {}

def is_valid(region, color):
    for neighbor in neighbors[region]:
        if neighbor in solution and solution[neighbor] == color:
            return False
    return True

def solve(index):
    if index == len(regions):
        return True

    region = regions[index]

    for color in colors:
        if is_valid(region, color):
            solution[region] = color
            if solve(index + 1):
                return True
            solution.pop(region)

    return False

solve(0)

print("Map Coloring Solution:")
for region in solution:
    print(region, "->", solution[region])