import pyshark

# Đường dẫn đến file pcapng
path = r"C:/Users/Nitro V/Desktop/bachangktraheso2.pcapng"

# Tạo đối tượng đọc file, lọc các gói HTTP Request
cap = pyshark.FileCapture(path, display_filter='http.request')

print("Phân tích gói HTTP REQUEST chứa từ khóa 'login' hoặc 'test'\n")

# Duyệt qua từng gói tin
for i, pkt in enumerate(cap):
    try:
        # Chuyển nội dung HTTP về chữ thường
        http_info = str(pkt).lower()

        if 'login' in http_info or 'test' in http_info:
            print("=" * 60)
            print(f"Gói #{i+1} có chứa từ khóa!")

            # Thời gian bắt gói
            print("Thời gian:", pkt.sniff_time)

# TẦNG 2: Data Link Layer 
            if hasattr(pkt, 'eth'):
                print("MAC nguồn:", pkt.eth.src)
                print("MAC đích:", pkt.eth.dst)
                print("Loại giao thức tầng 2:", pkt.eth.type)
            else:
                print("Không có thông tin tầng 2 (ETH)")

# TẦNG 3: Network Layer
            if hasattr(pkt, 'ip'):
                print("IP nguồn:", pkt.ip.src)
                print("IP đích:", pkt.ip.dst)
                print("Giao thức tầng 3:", pkt.transport_layer)

                # Port nguồn và đích nếu là TCP hoặc UDP
                if pkt.transport_layer in ['TCP', 'UDP']:
                    layer = pkt[pkt.transport_layer.lower()]
                    print("Port nguồn:", layer.srcport)
                    print("Port đích:", layer.dstport)
            else:
                print("Không có thông tin tầng 3 (IP)")

    except Exception as e:
        print(f"Lỗi tại gói #{i+1}: {e}")