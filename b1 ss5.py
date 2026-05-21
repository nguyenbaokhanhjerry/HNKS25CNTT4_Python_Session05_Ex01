branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đồng")

# Lỗi: Đoạn code trên đang in biến revenue nhưng biến này chỉ lưu giá trị cuối cùng được nhập nên kết quả sẽ sai logic và chương trình chưa lưu doanh thu của từng chi nhánh từng tháng.
# Fix

branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

revenues = {}
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        revenues[(branch, month)] = revenue
print("\n-------------- Kết quả --------------")

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: {revenues[(branch, month)]} triệu đồng")