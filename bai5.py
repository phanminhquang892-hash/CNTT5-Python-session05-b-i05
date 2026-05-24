
while True:
    
    print("========== MENU ==========\n")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    
    choice = input("Nhập lựa chọn: ")
    
    if choice == "1":
        count =  int(input("Nhập số lượng chi nhánh: "))
        
        max_branch = 0
        max_name = ""
        class_min = ""
        
        for i in range(1, count + 1):
            print(f"Chi nhánh {i}:")
            
            class_count = int(input("Nhập số lượng lớp: "))
            total_students = 0
            
            for j in range(1, class_count + 1):
                while True:
                    students = int(input(f"Nhập số lượng học viên lớp {j}: "))
                    
                    if students < 0:
                        print("Số lượng học viên không hợp lệ. Vui lòng nhập lại.")
                        continue
                    break
                total_students += students
                
                if students < 10:
                    class_min += f"Chi nhánh {i} - Lớp {j} : {students} học viên\n"
                    
            print(f"Tổng số học viên chi nhánh {i}: {total_students}")

            if total_students > max_branch:
                max_branch = total_students
                max_name = f"Chi nhánh {i}"
                
        print(f"Chi nhánh có nhiều học viên nhất: {max_name} : {max_branch} học viên.")
        
        if class_min == "":
            print("Không có lớp nào có ít hơn 10 học viên.")
            
        else:
            print(f"Danh sách lớp dưới 10 học viên:\n{class_min}")
        
    elif choice == "2":

        print("\n===== HƯỚNG DẪN SỬ DỤNG =====")
        print("Người dùng cần nhập số lượng chi nhánh.")
        print("Mỗi chi nhánh sẽ nhập số lớp học tương ứng.")
        print("Tiếp theo nhập số học viên của từng lớp.")
        print("Hệ thống sẽ tự động thống kê tổng học viên.")
        print("Các lớp dưới 10 học viên sẽ được cảnh báo.")
        print("Không được nhập số học viên âm.")
        
    elif choice == "3":

        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")
        
    