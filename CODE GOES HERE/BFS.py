from MapSample import test_nodes
from copy import copy, deepcopy

def find_most_treasure_bfs(nodes, height):
    return find_bfs(nodes, height, "Treasure", True)


def find_most_mystery_bfs(nodes, height):
    return find_bfs(nodes, height, "Mystery", True)


def find_safest_bfs(nodes, height):
    return find_bfs(nodes, height, "Enemy", False)


def find_most_dangerous_bfs(nodes, height):
    return find_bfs(nodes, height, "Enemy", True)

def find_bfs(nodes, height, type, find_highest):
    traversal_list = []
    final_traversal_list = []
    queue = []

    for node in nodes:
        if node.y == height-1:
            traversal = [node.ID]
            value = 1 if node.type == type else 0
            traversal_list.append([traversal, value])
            queue.append(node)

    # print(f"traversal list: {traversal_list}")
    # print("QUEUE")
    # print_queue(queue)

    while len(queue) > 0:
        node = queue[0]
        for connected in node.connected:
            traversal = deepcopy(traversal_list[0][0])
            traversal.append(connected)

            value = copy(traversal_list[0][1])
            value += 1 if nodes[connected].type == type else 0

            traversal_list.append([traversal, value])
            queue.append(nodes[connected])
            # print(f"enqueued {connected}")
            # print_queue(queue)

        # print("Traversals:", traversal_list)
        if len(traversal_list[0][0]) == height:
            final_traversal_list.append(traversal_list[0])
        traversal_list.pop(0)
        # print(f"dequeued {queue[0].ID}")
        queue.pop(0)

    # print_queue(queue)
    # print("TRAVERSAL")
    # for traversal in traversal_list:
    #     print(traversal)
    # print(final_traversal_list)

    final_traversal = []
    if find_highest:
        max = -1
        for traversal in final_traversal_list:
            if traversal[1] > max:
                max = traversal[1]
                final_traversal = traversal
    else:
        min = 999999
        for traversal in final_traversal_list:
            if traversal[1] < min:
                min = traversal[1]
                final_traversal = traversal
    return final_traversal


def print_queue(queue):
    if len(queue) == 0:
        print("queue is empty")
        return

    print("current queue: ", end="")
    for node in queue:
        print(f"{node.ID} ", end="")
    print()


# if __name__ == "__main__": function used to TEST  [DEBUG ONLY]
#     print(find_most_treasure_dfs(test_nodes, 3))
