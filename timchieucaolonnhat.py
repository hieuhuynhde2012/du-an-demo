# Đề bài:
# Viết chương trình nhập vào chiều cao của 3 bạn a, b, c. 
# Xuất ra màn hình bạn có chiều cao nhất.

# Nhập chiều cao từ bàn phím
a = int(input("Chiều cao của bạn a (cm): "))
b = int(input("Chiều cao của bạn b (cm): "))
c = int(input("Chiều cao của bạn c (cm): "))

# So sánh để tìm bạn cao nhất
if a >= b and a >= c:
    print("Bạn cao nhất là a")
elif b >= a and b >= c:
    print("Bạn cao nhất là b")
else:
    print("Bạn cao nhất là c")
