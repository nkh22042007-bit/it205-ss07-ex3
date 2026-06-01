# --- 3. Mã Nguồn Cập Nhật & Sửa Lỗi (Refactored Code) ---

# Khởi tạo dữ liệu đầu vào gốc từ hệ thống
transaction = "  nguyEn van a | PYTHON-01 | 1500000 | paid "

# BƯỚC 1: Tách chuỗi chính xác bằng dấu "|"
# Kết quả trả về một danh sách (list) các chuỗi con
parts = transaction.split("|")

# BƯỚC 2: Bóc tách, làm sạch (strip) từng phần tử và chuẩn hóa theo yêu cầu
# 1. Chuẩn hóa tên học viên sang dạng Title Case
student_name = parts[0].strip().title()

# 2. Làm sạch mã khóa học
course_code = parts[1].strip()

# 3. Ép kiểu số tiền về số nguyên (int) để chuẩn bị định dạng số
amount = int(parts[2].strip())

# 4. Chuẩn hóa trạng thái sang chữ IN HOA
status = parts[3].strip().upper()

# BƯỚC 3: Định dạng hiển thị số tiền có dấu phẩy phân cách hàng nghìn
# Sử dụng f-string với cú pháp {biến:,}
formatted_amount = f"{amount:,} VND"

# --- HIỂN THỊ BÁO CÁO GIAO DỊCH THEO ĐỊNH DẠNG ---
print("\n" + "="*40)
print(f"Học viên   : {student_name}")
print(f"Khóa học   : {course_code}")
print(f"Số tiền    : {formatted_amount}")
print(f"Trạng thái : {status}")
print("="*40)