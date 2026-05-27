i = 0
total_money = 0
invoice_count = 0
big_invoice_count = 0

while True:
    i += 1

    client = int(input(f"\nKhách hàng {i} - Nhập giá trị hóa đơn: "))
    continue_program = input("Có muốn nhập tiếp không? (C/K): ").lower().strip();

    total_money += client;

    if (client >= 1000000):
        big_invoice_count += 1

    if (continue_program == "k"):
        break

if(i > 0):
    percent = (big_invoice_count / i) * 100
else:
    percent = 0
    
print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {i} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total_money}.")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {big_invoice_count} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {percent}% trên tổng số đơn hàng.")