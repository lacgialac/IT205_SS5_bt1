branch_count = int(input("nhap vao so chi nhanh: "))
month=3

for i in range (1, branch_count + 1):
    print(f"doanh thu chi nhanh {i} la: ")
    for j in range(1, month+1):
        values = float(input(f"thang {j}: "))
        print(f"doanh thu thang {j} la: {values}")
