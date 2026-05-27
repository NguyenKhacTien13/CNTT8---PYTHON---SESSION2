name = input("Nhập họ và tên bệnh nhân: ").strip()
age = int(input("Nhập tuổi bệnh nhân: "))

if name == "" or age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")

else:
    if age < 6:
        classification = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."

    elif age >= 80:
        classification = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."

    else:
        classification = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

    print("\n===== PHIẾU KHÁM BỆNH =====")
    print("Họ và tên:", name)
    print("Tuổi:", age)
    print("Kết quả phân luồng:", classification)