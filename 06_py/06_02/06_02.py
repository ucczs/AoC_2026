import math

PATH = "/home/fibonacci/new_partition/git/AoC/AoC_2026/06_py/06_02/"

class Node:
    def __init__(self, id, connected, unconnected):
        self.id = id
        self.connected = connected
        self.unconnected = unconnected
    
    def add_unconnected(self, unconnected):
        self.unconnected += unconnected

    def add_connection(self, id):
        self.connected.append(id)
        self.unconnected.remove(id)

    def __str__(self):
        return f"{self.id=}\t{self.connected=}\t{self.unconnected=}"

def find_node_with_unconn(nodes, id):
    for node in nodes:
        if id in node.unconnected:
            return node
    return None

def add_connection_both(node1, node2):
    node1.add_connection(node2.id)
    node2.add_connection(node1.id)

def print_map(map, id_flag):
    for row in map:
        if id_flag:
            id_row = []
            for el in row:
                id_row.append(el.id if el is not None else None)
            print(id_row)
        else:
            print(row)

with open(PATH + 'input.txt') as f:
# with open(PATH + 'test.txt') as f:
    lines = f.readlines()

conn_dict = {}

for line in lines:
    line = line.strip()
    node = line.split("-")[0]
    connections = line.split("-")[1].split(",")
    if node not in conn_dict:
        conn_dict[node] = Node(node, [], connections)
    else:
        conn_dict[node].add_unconnected(connections)
    for conn in connections:
        if conn not in conn_dict:
            conn_dict[conn] = Node(conn, [], [node])
        else:
            conn_dict[conn].add_unconnected([node])

dimension = int(math.sqrt(len(conn_dict)))
light_map = [[None] * dimension for _ in range(dimension)]

inside = list(conn_dict.values())

corners = []
edges   = []
inside_tmp = []
for conn in inside:
    if len(conn.unconnected) == 2:
        corners.append(conn)
    elif len(conn.unconnected) == 3:
        edges.append(conn)
    else:
        inside_tmp.append(conn)

light_map[0][0] = corners.pop()

for i in range(dimension-2):
    current_id = light_map[0][i].id
    next_edge = find_node_with_unconn(edges, current_id)
    edges.remove(next_edge)
    light_map[0][i+1] = next_edge
    add_connection_both(light_map[0][i], light_map[0][i+1])

corner_tr = find_node_with_unconn(corners, light_map[0][-2].id)
corners.remove(corner_tr)
light_map[0][-1] = corner_tr
add_connection_both(light_map[0][-1], light_map[0][-2])

for i in range(dimension-2):
    current_id = light_map[i][0].id
    next_edge = find_node_with_unconn(edges, current_id)
    edges.remove(next_edge)
    light_map[i+1][0] = next_edge
    add_connection_both(light_map[i][0], light_map[i+1][0])

corner_bl = find_node_with_unconn(corners, light_map[-2][0].id)
corners.remove(corner_bl)
light_map[-1][0] = corner_bl
add_connection_both(light_map[-1][0], light_map[-2][0])

for i in range(dimension-2):
    current_id = light_map[-1][i].id
    next_edge = find_node_with_unconn(edges, current_id)
    edges.remove(next_edge)
    light_map[-1][i+1] = next_edge
    add_connection_both(light_map[-1][i], light_map[-1][i+1])

corner_br = find_node_with_unconn(corners, light_map[-1][-2].id)
corners.remove(corner_br)
light_map[-1][-1] = corner_br
add_connection_both(light_map[-1][-1], light_map[-1][-2])

for i in range(dimension-2):
    current_id = light_map[i][-1].id
    next_edge = find_node_with_unconn(edges, current_id)
    edges.remove(next_edge)
    light_map[i+1][-1] = next_edge
    add_connection_both(light_map[i][-1], light_map[i+1][-1])

add_connection_both(light_map[-1][-1], light_map[-2][-1])



# light_map[0][2] = find_node_with_unconn(edge, light_map[0][1].id)



print_map(light_map, True)