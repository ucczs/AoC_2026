PATH = "/home/fibonacci/new_partition/git/AoC/AoC_2026/06_py/06_01/"

with open(PATH + 'input.txt') as f:
# with open(PATH + 'test_6.txt') as f:
    lines = f.readlines()

conn_dict = {}

for line in lines:
    line = line.strip()
    node = line.split("-")[0]
    connections = line.split("-")[1].split(",")
    print(node)
    print(connections)
    if node not in conn_dict:
        conn_dict[node] = connections
    else:
        conn_dict[node] += connections
    for conn in connections:
        if conn not in conn_dict:
            conn_dict[conn] = [node]
        else:
            conn_dict[conn].append(node)

while len(conn_dict) > 1:
    remove_nodes = []
    for node in conn_dict:
        if len(conn_dict[node]) < 4:
            remove_nodes.append(node)

    for remove_node in remove_nodes:
        conn_dict.pop(remove_node, None)

    for node in conn_dict:
        remain_conns = [x for x in conn_dict[node] if x not in remove_nodes]
        conn_dict[node] = remain_conns

print(conn_dict)



