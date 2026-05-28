branch_court = int(input("Nhập số lượng chi nhánh: "))
month_court = 3
result = ""

for branch in range (1, branch_court + 1):
    for month in range (1, month_court + 1):
        revenue = int(input(f"Nhập doanh thu chi nhánh {branch}, tháng {month}: "))

        result += f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"
    print ()
print ("-------------- KẾT QUẢ -----------------")
print (result)

# CÁCH DUYỆT TRÊN ĐỀ BÀI KHÔNG GOM DỮ LIỆU THEO CHI NHÁNH VÌ 
# KHI MONTH = 1, BRANCH BÊN TRONG SẼ CHẠY 3 LẦN, ĐỒNG NGHĨA VỚI VIỆC CHI NHÁNH SẼ TĂNG LÊN 
# THAY VÌ SỐ THÁNG, THEO YÊU CẦU NGHIỆP VỤ, VÒNG LẶP NGOÀI NÊN NHẬP THEO BRANCH 
# ĐỂ CÓ THỂ QUẢN LÝ DỄ DÀNG HƠN, VÒNG LẶP TRONG THÌ NÊN LẶP THEO THÁNG ĐỂ NGƯỜI DÙNG CÓ THỂ 
# NHẬP 1 LẦN 3 THÁNG CHO CHI NHÁNH ĐÓ