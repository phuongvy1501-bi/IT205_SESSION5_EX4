# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP (YÊU CẦU BẮT BUỘC)
#
# A. Phân tích Input/Output:
#    - Input: 
#      + so_chi_nhanh (int): Số lượng chi nhánh cần kiểm tra.
#      + so_hoc_vien (int): Số học viên đi học của từng lớp (mỗi chi nhánh có định 2 lớp).
#    - Output: 
#      + Đánh giá trạng thái lớp học (ổn định / cần nhắc nhở).
#      + Các thông báo lỗi theo Edge Cases (bẫy dữ liệu).
#
# B. Đề xuất giải pháp & Xử lý Edge Cases:
#    - Sử dụng vòng lặp `for` ngoài để duyệt qua từng chi nhánh.
#    - Sử dụng vòng lặp `for` trong để duyệt cố định 2 lớp học cho mỗi chi nhánh.
#    - Xử lý Bẫy 1 (Số học viên < 0): Dùng vòng lặp `while True` khi nhập liệu. Nếu 
#      nhập số âm, in thông báo lỗi và lặp lại việc nhập đến khi nào >= 0 mới bẻ gãy 
#      vòng lặp (break) để đi tiếp.
#    - Xử lý Bẫy 2 & Đánh giá: Dùng cấu trúc `if-elif-else`:
#      + Nếu == 0: In thông báo vắng toàn bộ và bỏ qua.
#      + Nếu >= 20: In lớp học ổn định.
#      + Nếu < 20: In lớp cần nhắc nhở.
#
# C. Thiết kế thuật toán (Pseudocode):
#    Nhập so_chi_nhanh
#    Duyệt chi_nhanh từ 1 đến so_chi_nhanh:
#        Duyệt lop từ 1 đến 2:
#            Lặp vô hạn (while True):
#                Nhập so_hoc_vien
#                Nếu so_hoc_vien < 0:
#                    In "Số học viên không hợp lệ. Vui lòng nhập lại."
#                Ngược lại:
#                    Thoát vòng lặp nhập liệu (break)
#            Nếu so_hoc_vien == 0:
#                In "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
#            Nếu so_hoc_vien >= 20:
#                In "Lớp học ổn định"
#            Nếu so_hoc_vien < 20 và > 0:
#                In "Lớp cần được nhắc nhở theo dõi"

# (2) TRIỂN KHAI CODE
# Nhập số lượng chi nhánh từ người dùng
so_chi_nhanh = int(input("Nhập số lượng chi nhánh: "))

# Vòng lặp ngoài: Duyệt qua từng chi nhánh
for chi_nhanh in range(1, so_chi_nhanh + 1):
    print(f"\nChi nhánh {chi_nhanh}:")
    
    # Vòng lặp trong: Mỗi chi nhánh luôn có 2 lớp học
    for lop in range(1, 3):
        
        # Bẫy 1: Yêu cầu nhập lại nếu số học viên không hợp lệ (số âm)
        while True:
            so_hoc_vien = int(input(f"Nhập số học viên đi học của lớp {lop}: "))
            
            if so_hoc_vien < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                # Vòng lặp while sẽ tiếp tục chạy để người dùng nhập lại
            else:
                break # Dữ liệu đã hợp lệ (>= 0), thoát khỏi vòng lặp nhập
                
        # Bẫy 2 & Đánh giá trạng thái (Chỉ chạy khi dữ liệu đã hợp lệ)
        if so_hoc_vien == 0:
            print(f"Chi nhánh {chi_nhanh} - Lớp {lop}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        elif so_hoc_vien >= 20:
            print(f"Chi nhánh {chi_nhanh} - Lớp {lop}: Lớp học ổn định")
        else:
            print(f"Chi nhánh {chi_nhanh} - Lớp {lop}: Lớp cần được nhắc nhở theo dõi")