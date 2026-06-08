"""
Tuple product_info ban đầu có 4 phần tử 
Phần tử "SP001" đang nằm ở index 0 
lý do lấy sai mã sp Vì product_info[1] là "Áo polo nam"
"Áo polo nam" nằm ở index 1 
lý do lấy sai tên sp Vì product_info[2] là "Size L"
product_length = product_info.length() lỗi vì tuple ko có phương thức length 
Muốn đếm số phần tử trong tuple, cần dùng hàm len()
product_info[3] = 279000 ko hợp lệ là vì tuple là bất biến ko thể thay đổi
tuple ko cho phép sửa trực tiếp phần tử 
Muốn cập nhật giá bán từ 299000 thành 279000 cần :phải tạo tuple mới
"""

product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)

product_info = (
    product_info[0],
    product_info[1],
    product_info[2],
    279000
)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)