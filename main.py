import random
from Node import Node
from DFS import find_dfs, find_most_treasure_dfs, find_most_mystery_dfs, find_safest_dfs, find_most_dangerous_dfs
from BFS import find_bfs, find_most_treasure_bfs, find_most_mystery_bfs, find_safest_bfs, find_most_dangerous_bfs
from Display import display
import time

# The flow is 8x12 grid and adding nodes -> add edges -> add type


poolType = ["Enemy", "Enemy", "Enemy", "Enemy", "Enemy", "Enemy", "Enemy", "Enemy", "Mystery", "Mystery", "Mystery", "Mystery", "Mystery", "Treasure", "Treasure", "Treasure", "Rest", "Rest", "Rest", "Merchant"]

nodes = []

def isValid(CurrentRow, PrevRow, i):
    count = len(CurrentRow)
    edge = (i == 0 or i == 11)
    if count < (3 if edge else 1):
        return False
    if edge and count > 5:
        return False
    if i != 0:
        for n in PrevRow:
            if not any(abs(c.x - n.x) <= 2 for c in CurrentRow): # every upper node needs a lower node within 2 columns
                return False
        for c in CurrentRow:
            if not any(abs(c.x - n.x) <= 2 for n in PrevRow): # every lower node needs an upper node within 2 columns
                return False
    return True
    
    

def addType(A, poolType, nodes):
    if(A.y == 0):
        A.type = "Rest"
        return
    elif(A.y == 11):
        A.type = "Enemy"
        return
    forbidden = []
    for targetID in A.connected:
        targetType = nodes[targetID].type
        if targetType in ("Rest", "Treasure", "Merchant"):
            forbidden.append(targetType)
    allowed = [t for t in poolType if t not in forbidden]
    A.type = random.choice(allowed)
    
    
    
    
#Start

totalCount = 0
PrevRow = []                     
for i in range(12):
    attempts = 0
    while True:
        CurrentRow = []   #clears out if not valid
        RowNodeCount = 0
    
        for j in range(8):
            if (i == 0 or i == 11) and RowNodeCount == 5:
                break             # quota reached
            
            if i != 0 and not any(abs(n.x - j) <= 2 for n in PrevRow):
                continue #skips that spot if it leads to having orphan node (no connection can happen)
        
            minimum = 3 if (i == 0 or i == 11) else 1
            needed = minimum - RowNodeCount
            CellLeft = 8 - j

            force = False
            for n in PrevRow:
                if j == min(n.x + 2, 7) and not any(abs(c.x - n.x) <= 2 for c in CurrentRow):
                    force = True
                    break
        
            if(force or needed == CellLeft or random.randint(0,1)): #forcing to spawn nodes to met the quota or if there should be a node on that spot or just flip a coin
                CurrentRow.append(Node(j, i))
                RowNodeCount += 1
                
        if isValid(CurrentRow, PrevRow, i):
            break           


        attempts += 1
        if attempts > 1000:
            grid = [[0] * 8 for _ in range(12)]
            for node in nodes:            # accepted rows
                grid[node.y][node.x] = 1
            for node in CurrentRow:       # the row that keeps failing
                grid[node.y][node.x] = 1
            for row in grid:
                line = ""
                for v in row:
                    line += str(v) + " "
                print(line)
            raise Exception("Could not generate row " + str(i))

        
    for node in CurrentRow:
        node.ID = totalCount
        totalCount += 1
    nodes.extend(CurrentRow) #appends all nodes in that row
    PrevRow = CurrentRow
    
    CurrentRow = []
    RowNodeCount = 0
            

#edge gen
for i in range(1, 12):
    start = split = end = None
    for idx in range(len(nodes)):
        if nodes[idx].y == i - 1 and start is None:
            start = idx
        if nodes[idx].y == i:
            if split is None:
                split = idx
            end = idx
        if nodes[idx].y > i:
            break

    boundary = start
    for s in range(split, end + 1): #low
        src = nodes[s]
        for t in range(boundary, split): #up
            if abs(nodes[t].x - src.x) <= 2:
                src.addtoConnected(nodes[t].ID)
                boundary = t
                

#checker (we all hope this doesnt print)
for node in nodes:
    if node.y != 0 and not node.connected:
        print("Edge gen failed at node " + str(node.ID) + " which means orphan")

#Add type to the nodes LOL super simple and short
for i in range(len(nodes)):
    addType(nodes[i], poolType, nodes)
    
#adjacency matrix
n = len(nodes)
matrix = [[0] * n for _ in range(n)]
for node in nodes:
    for targetID in node.connected:
        matrix[node.ID][targetID] = 1
        
        
for row in matrix:
    print(" ".join(str(v) for v in row))

#Adjacency list
for node in nodes:
    print(node.ID, "->", node.connected)

print("\nBFS here")
start = time.perf_counter()
print(f"BFS | Most Treasure: {find_most_treasure_bfs(nodes, 12)}")
print(f"BFS | Most Mystery: {find_most_mystery_bfs(nodes, 12)}")
print(f"BFS | Safest: {find_safest_bfs(nodes, 12)}")
print(f"BFS | Most Dangerous: {find_most_dangerous_bfs(nodes, 12)}")
end = time.perf_counter()
print("BFS | Elapsed:", end - start, "seconds")

print("\nDFS here")
start2 = time.perf_counter()
print(f"DFS | Most Treasure: {find_most_treasure_dfs(nodes, 12)}")
print(f"DFS | Most Mystery: {find_most_mystery_dfs(nodes, 12)}")
print(f"DFS | Safest: {find_safest_dfs(nodes, 12)}")
print(f"DFS | Most Dangerous: {find_most_dangerous_dfs(nodes, 12)}")
end2 = time.perf_counter()
print("DFS | Elapsed:", end2 - start2, "seconds")

#call display here
display(nodes)