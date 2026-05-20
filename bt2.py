for i in range(3):
    days = int(input(f"Nhập ngày công nhân viên {i+1}: "))

    if days == 0:
        print("Cảnh báo: Nhân viên nghỉ không lương!")
        continue  

    bonus = days * 100000
    print("Thưởng:", bonus)
    print("Đã gửi email thông báo thưởng")