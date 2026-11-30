from Node import Node

test_nodes = []
a = Node(0, 2)
a.ID = 0
b = Node(1, 2)
b.ID = 1
c = Node(0, 1)
c.ID = 2
d = Node(1, 1)
d.ID = 3
e = Node(2, 1)
e.ID = 4
f = Node(0, 0)
f.ID = 5
g = Node(1, 0)
g.ID = 6
h = Node(2, 0)
h.ID = 7

b.type = "Treasure"
c.type = "Treasure"
d.type = "Treasure"
e.type = "Treasure"
h.type = "Treasure"

test_nodes.append(a)
test_nodes.append(b)
test_nodes.append(c)
test_nodes.append(d)
test_nodes.append(e)
test_nodes.append(f)
test_nodes.append(g)
test_nodes.append(h)

a.addtoConnected(c.ID)
b.addtoConnected(c.ID)
b.addtoConnected(d.ID)
b.addtoConnected(e.ID)
c.addtoConnected(f.ID)
d.addtoConnected(g.ID)
e.addtoConnected(h.ID)