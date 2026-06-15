students = [
    {
        "id": "SV001",
        "name": "Nguyen Van A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0,
        "average": 8.17,
        "rank": "Giỏi"
    }
]

while True:
    print("\n===== QUẢN LÝ SINH VIÊN =====")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm sinh viên")
    print("3. Cập nhật điểm")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Thống kê học lực")
    print("7. Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        if len(students) == []:
            print("Danh sách sinh viên trống")
            continue
        else:
            print("\n Mã SV | Họ Tên | Toán | Lý | Hóa | Điểm TB | Học Lực")
            for student in students:
                print(f"{student['id']} | " 
                      f"{student['name']} | " 
                      f"{student['math']} | " 
                      f"{student['physics']} | " 
                      f"{student['chemistry']} | "
                      f"{student['average']} | "
                      f"{student['rank']}"
                      )
                
    elif choice == "2":
        student_id = input("Nhập mã sinh viên: ")
        if student_id == "":
            print("Mã sinh viên không được để trống")
        else:
            duplicate = False
            for student in students:
                if student["id"] == student_id:
                    duplicate = True
                    break
            
            if duplicate:
                print("Mã SV không tồn tại")
            else:
                name = input("Nhập tên sinh viên: ").strip()
                if name == "":
                    print("Tên sinh viên không được để trống")
                else:
                    try:
                        math = float(input("Nhập điểm Toán: "))
                        physics = float(input("Nhập điểm Lý: "))
                        chemistry = float(input("Nhập điểm Hóa: "))

                        if math < 0 or math > 10 or \
                            physics < 0 or physics > 10 or \
                            chemistry < 0 or chemistry > 10:
                            print("Điểm số phải từ 0 đến 10")
                        else:
                            average = round((math + physics + chemistry) / 3,2)

                            if average < 5:
                                rank = "Yếu"
                            elif average >= 5 and average < 7:
                                rank = "Trung bình"
                            elif average >= 7 and average < 8:
                                rank = "Khá"
                            else :
                                rank = "Giỏi"

                            students.append({
                                "id": student_id,
                                "name": name,
                                "math": math,
                                "physics": physics,
                                "chemistry": chemistry,
                                "average": average,
                                "rank": rank
                            })
                            print("Thêm sinh viên thành công")

                    except ValueError:
                        print("Điểm phải là số")
    
    elif choice == "3":
        student_id = input("Nhập mã sinh viên cần cập nhật: ")

        found = False

        for student in students:
            if student["id"] == student_id:
                found = True

                try:
                    math = float(input("Nhập điểm Toán: "))
                    physics = float(input("Nhập điểm Lý: "))
                    chemistry = float(input("Nhập điểm Hóa: "))

                    if math < 0 or math > 10 or \
                            physics < 0 or physics > 10 or \
                            chemistry < 0 or chemistry > 10:
                            print("Điểm số phải từ 0 đến 10")
                    else:
                        average = round((math + physics + chemistry) / 3,2)

                        if average < 5:
                            rank = "Yếu"
                        elif average >= 5 and average < 7:
                            rank = "Trung bình"
                        elif average >= 7 and average < 8:
                            rank = "Khá"
                        else:
                            rank = "Giỏi"

                        student["math"] = math
                        student["physics"] = physics
                        student["chemistry"] = chemistry
                        student["average"] = average
                        student["rank"] = rank

                        print("Cập nhật thành công")


                except ValueError:
                    print("Điểm phải là số")
                
                break
        
        if not found:
            print("Không tìm thấy sinh viên")

    elif choice == "4":
        student_id = input("Nhập mã sinh viên cần xóa: ")
        found = False

        for student in students:
            if student["id"] == student_id:
                confirm = input ("Bạn có chắc muốn xóa? (yes/no): ")
                if confirm.lower() == "yes":
                    student.remove(student)
                    print("Xóa thành công")
                else:
                    print("Đã hủy xóa")

                found = True
                break

        if not found:
            print("Không tìm thấy sinh viên")

    elif choice == "6":
        gioi = 0
        kha = 0
        trung_binh = 0
        yeu = 0

        for student in students:
            if student["rank"] == "Giỏi":
                gioi += 1
            elif student["rank"] == "Khá":
                kha += 1
            elif student["rank"] == "Trung bình":
                trung_binh += 1
            else:
                yeu += 1

        print("\nTHỐNG KÊ HỌC LỰC")
        print("Giỏi: ", gioi)
        print("Khá: ", kha)
        print("Trung bình: ", trung_binh)
        print("Yếu: ", yeu)

    elif choice == "7":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")
