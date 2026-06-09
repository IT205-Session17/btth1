# Phân Tích Kỹ Thuật
# # Cơ chế hoạt động và ưu thế tốc độ của maketrans và translate:
# str.maketrans(x, y, z): Hàm này dùng để khởi tạo một "Bảng ánh xạ" (Translation Table). Về bản chất hàn lâm, nó tạo ra một Dictionary chứa các mã Unicode (Int) ánh xạ chéo sang nhau. Khi ta truyền danh sách ký tự rác vào tham số thứ 3 (z), bảng ánh xạ sẽ gán các ký tự đó với giá trị None (hiểu nôm na là lệnh xóa bỏ).
# str.translate(table): Khi ta truyền bảng ánh xạ trên vào hàm translate, Python sẽ thực thi việc quét và bóc tách chuỗi hoàn toàn bằng mã C (Native C) chạy ngầm bên dưới tầng CPython của hệ điều hành.


raw_logs = []
processed_logs = []

def get_validate_input(prompt: str, input_type: str = "str"):
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("Dữ liệu không được để trống! Nhập lại")
            continue
        return user_input

def clean_raw_logs():
    """Nhập chuỗi log thô, sử dụng maketrans và translate để loại bỏ ký tự rác !@#$."""
    global raw_logs
    print("NẠP DỮ LIỆU LOG")
    user_input = get_validate_input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    garbage_chars = "!@#$"
    mapping_table = str.maketrans("", "", garbage_chars)
    cleaned_input = user_input.translate(mapping_table)
    
    raw_lines = cleaned_input.split(";")
    raw_logs = [line.strip() for line in raw_lines if line.strip()]
    
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_warning_logs():
    """Sử dụng List Comprehension để lọc nhanh các log chứa ERROR hoặc CRITICAL."""
    global processed_logs
    print("LỌC CẢNH BÁO")
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return
        
    processed_logs = [log for log in raw_logs if "error" in log.lower() or "critical" in log.lower()]
    
    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm nào.")
    else:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")

def mask_ip_addresses():
    """Mã hóa 2 dải cuối của địa chỉ IP trong processed_logs sang định dạng *.* và trả về list mới."""
    print("MẠ HÓA IP")
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return []
        
    if not processed_logs:
        print("Chưa có log cảnh báo nào được lọc để mã hóa IP.")
        return []
        
    masked_list = []
    for log in processed_logs:
        words = log.split()
        new_words = []
        for word in words:
            if "." in word:
                ip_parts = word.split(".")
                if len(ip_parts) == 4:
                    masked_ip = f"{ip_parts[0]}.{ip_parts[1]}.*.*"
                    new_words.append(masked_ip)
                    continue
            new_words.append(word)
        masked_list.append(" ".join(new_words))
        
    print("Báo cáo log an toàn:")
    for idx, log in enumerate(masked_list, start=1):
        print(f"{idx}. {log}")
        
    return masked_list

def display_menu():
    print("SECURITY LOG ANALYZER")
    print("1. Nhập và làm sạch dữ liệu Log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")

def main():
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ")
        
        match choice:
            case "1":
                clean_raw_logs()
            case "2":
                filter_warning_logs()
            case "3":
                mask_ip_addresses()
            case "4":
                print("Thoát!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại số từ 1-4!")

main()