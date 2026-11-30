from operator import itemgetter
from MapSample import test_nodes

def find_most_treasure_dfs(nodes, height):
    return find_dfs(nodes, height, "Treasure", True)


def find_most_mystery_dfs(nodes, height):
    return find_dfs(nodes, height, "Mystery", True)


def find_safest_dfs(nodes, height):
    return find_dfs(nodes, height, "Enemy", False)


def find_most_dangerous_dfs(nodes, height):
    return find_dfs(nodes, height, "Enemy", True)

def find_dfs(nodes, height, type, find_highest):
    stack = []
    visited = set()
    traversal_list = []

    for node in nodes:
        if node.y == height - 1:
            value = 1 if node.type == type else 0
            stack.append((node, [node.ID], value))
            visited.add(node.ID)

    while len(stack) > 0:
        curr, path, count = stack.pop()


        unvisited_neighbors = [ nodes [connected] for connected in curr.connected
                               if nodes [connected].ID not in path
                            ] #creates list of unvisited neighbors

        if len(unvisited_neighbors) == 0:
            traversal_list.append([path, count]) #end reached, saved branch as part of the traversal list
        else:
            for neighbor in unvisited_neighbors:
                next_count = count + (1 if neighbor.type == type else 0)
                stack.append((neighbor, path + [neighbor.ID], next_count))
                
        #print(f"popped {curr.ID}") #checks curr to check if stack is working as intended [DEBUG ONLY]
        #print_stack(stack)


    if traversal_list and find_highest:
        highest_count = max(traversal_list, key=itemgetter(1))[1] #we store the highest number of key elements into best count
        best_path = next((entry for entry in traversal_list if entry[1] == highest_count))
        return best_path
    elif traversal_list and not find_highest :
        highest_count = min(traversal_list, key=itemgetter(1))[1] #we store the highest number of key elements into best count
        best_path = next((entry for entry in traversal_list if entry[1] == highest_count))
        return best_path
    else:
        return []

# function used to check if making the stack works [DEBUG ONLY]
# def print_stack(stack):
#     if len(stack) == 0:
#         print("stack empty")
#         return
#     print("current stack:", end="")
#     for node in stack:
#         print(f"{node.ID} ", end="")
#     print()    

# if __name__ == "__main__": function used to TEST  [DEBUG ONLY]
#     print(find_most_treasure_dfs(test_nodes, 3))
