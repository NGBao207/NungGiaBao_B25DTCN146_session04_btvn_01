total_amount = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
if total_amount >= 500000:
    discount = 0.1 * total_amount
    total_amount_new = total_amount - discount
    print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
    print("Số tiền được giảm giá: ",int(discount))
    print("Tổng tiền khách phải trả: ",int(total_amount_new))

else:
    print("Bạn không được giảm giá.")
    print("Tổng tiền phải trả: ",total_amount)