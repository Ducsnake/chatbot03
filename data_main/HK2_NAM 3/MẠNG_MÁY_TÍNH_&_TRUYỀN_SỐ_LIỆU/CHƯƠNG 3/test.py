import pyshark

# Đường dẫn đến file pcapng
path = r'D:/HK2 NAM 3/MẠNG MÁY TÍNH & TRUYỀN SỐ LIỆU/CHƯƠNG 3/abcdef.pcapng'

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

# HTTP Request (tầng 7)
            if hasattr(pkt.http, 'request_method'):
                print("Phương thức HTTP:", pkt.http.request_method)

            if hasattr(pkt.http, 'host') and hasattr(pkt.http, 'request_uri'):
                print("URL:", f"http://{pkt.http.host}{pkt.http.request_uri}")

            if hasattr(pkt.http, 'cookie'):
                print("Cookie:", pkt.http.cookie)

            if hasattr(pkt.http, 'file_data'):
                print("Payload:", pkt.http.file_data)

    except Exception as e:
        print(f"Lỗi tại gói #{i+1}: {e}")
