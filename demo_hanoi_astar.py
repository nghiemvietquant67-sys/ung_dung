import osmnx as ox
import networkx as nx
import random

print("1. Đang tải dữ liệu bản đồ khu vực Hoàn Kiếm, Hà Nội từ OpenStreetMap...")
# Tải mạng lưới giao thông (đường ô tô/xe máy)
G = ox.graph_from_place("Hoan Kiem, Hanoi, Vietnam", network_type="drive")
print(f"-> Đã tải xong! Đồ thị có {len(G.nodes)} giao lộ và {len(G.edges)} đoạn đường.")

# 2. Lấy ngẫu nhiên 2 điểm bắt đầu và kết thúc (thay vì GPS thật cho ví dụ)
nodes = list(G.nodes)
random.seed(42) # Set seed để kết quả ổn định
orig_node = random.choice(nodes)
dest_node = random.choice(nodes)

print(f"2. Bắt đầu tìm đường bằng thuật toán A*...")

# Định nghĩa hàm Heuristic (khoảng cách Haversine giữa 2 tọa độ lat/lon)
def heuristic(u, v):
    u_y, u_x = G.nodes[u]['y'], G.nodes[u]['x']
    v_y, v_x = G.nodes[v]['y'], G.nodes[v]['x']
    # Khoảng cách đường chim bay
    return ox.distance.great_circle_vec(u_y, u_x, v_y, v_x)

# 3. Chạy thuật toán A* (được tích hợp sẵn trong thư viện NetworkX)
try:
    shortest_path = nx.astar_path(G, orig_node, dest_node, heuristic=heuristic, weight='length')
    print(f"-> Tìm đường thành công! Lộ trình đi qua {len(shortest_path)} điểm.")
    
    # 4. Vẽ bản đồ và lưu thành file ảnh
    print("3. Đang xuất kết quả ra file ảnh hanoi_astar_route.png...")
    # Màu nền trắng, đường màu xám, lộ trình A* màu đỏ
    fig, ax = ox.plot_graph_route(
        G, shortest_path, 
        route_linewidth=4, 
        node_size=0, 
        bgcolor='white', 
        edge_color='#cccccc', 
        route_color='red', 
        save=True, 
        filepath='hanoi_astar_route.png'
    )
    print("✅ Hoàn tất! Bạn có thể mở file 'hanoi_astar_route.png' lên để xem.")

except nx.NetworkXNoPath:
    print("❌ Lỗi: Không có đường đi nào nối giữa 2 điểm này (có thể là đường cụt hoặc khác đảo). Hãy chạy lại kịch bản.")
