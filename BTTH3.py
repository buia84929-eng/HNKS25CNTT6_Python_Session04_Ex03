number_order = int(input("Nhập số lượng hóa đơn trong ca : "))
max_val = 0
min_val = 0
for order in range(1, number_order+1):
    invoice__value = float(input(f"Nhập giá trị hóa đơn {order} : "))
    if order ==1 :
        max_val = invoice__value
        min_val = invoice__value 
    elif max_val < invoice__value :
        max_val =  invoice__value
    elif min_val > invoice__value :
        min_val = invoice__value
        
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE----")
print(f"Hóa đơn có giá trị cao nhất: {max_val}")
print(f"Hóa đơn có giá trị thấp nhất : {min_val}")