heart_rate = int(input("Nhập nhịp tim bệnh nhân: "))

if heart_rate > 120:
    level = "RED"

elif heart_rate > 100:
    level = "YELLOW"

elif heart_rate < 60:
    level = "BLUE"

else:
    level = "GREEN"

print("Mức độ ưu tiên:", level)