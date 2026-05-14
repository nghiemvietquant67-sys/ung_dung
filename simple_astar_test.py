import networkx as nx
import matplotlib.pyplot as plt
import math

print("1. Đang khởi tạo bản đồ thu nhỏ...")
# 1. Tạo đồ thị (Graph) đơn giản thay vì tải từ Internet
G = nx.Graph()

# Định nghĩa các điểm giao lộ và tọa độ (x, y) của chúng
positions = {
    'S': (0, 0),  # Điểm bắt đầu
    'A': (1, 2),
    'B': (2, -1),
    'C': (3, 2),
    'D': (4, -1),
    'G': (5, 1)   # Điểm giao hàng (Đích)
}

# Thêm đỉnh vào đồ thị
for node, pos in positions.items():
    G.add_node(node, pos=pos)

# Thêm các đoạn đường nối giữa các điểm kèm độ dài (trọng số)
edges = [
    ('S', 'A', 2.5),
    ('S', 'B', 2.0),
    ('A', 'C', 2.0),
    ('B', 'C', 3.5),
    ('B', 'D', 2.5),
    ('C', 'G', 2.5),
    ('D', 'G', 1.5)
]

for u, v, weight in edges:
    G.add_edge(u, v, weight=weight)

# 2. Định nghĩa hàm Heuristic cho A*
# Heuristic ở đây là khoảng cách đường chim bay (Euclid) từ node hiện tại đến node đích
def heuristic(u, v):
    x1, y1 = positions[u]
    x2, y2 = positions[v]
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# 3. Chạy thuật toán A*
orig = 'S'
dest = 'G'
print(f"2. Bắt đầu tìm đường từ {orig} đến {dest} bằng thuật toán A*...")

# Gọi hàm A* có sẵn của thư viện networkx
path = nx.astar_path(G, orig, dest, heuristic=heuristic, weight='weight')
path_length = nx.astar_path_length(G, orig, dest, heuristic=heuristic, weight='weight')

print("\n================ KẾT QUẢ ================")
print(f"✅ Lộ trình ngắn nhất: {' ➔ '.join(path)}")
print(f"✅ Tổng quãng đường: {path_length}")
print("=========================================\n")

# 4. Trực quan hóa kết quả ra ảnh
print("3. Đang xuất file ảnh minh họa...")
plt.figure(figsize=(8, 5))
pos = nx.get_node_attributes(G, 'pos')

# Vẽ toàn bộ các con đường (màu xám)
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=1500, font_size=12, font_weight='bold')
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_color='blue')

# Bôi đậm lộ trình A* tìm được (màu đỏ)
path_edges = list(zip(path, path[1:]))
nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='lightgreen', node_size=1500)
nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=4)

plt.title(f"A* Pathfinding: {orig} -> {dest} (Quãng đường: {path_length})", fontsize=14)
plt.axis('off')
plt.tight_layout()
plt.savefig("simple_astar_result.png")

print("Hoàn tất! Đã lưu ảnh 'simple_astar_result.png'")
