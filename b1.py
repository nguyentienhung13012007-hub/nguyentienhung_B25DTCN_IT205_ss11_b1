# tuple ban đầu có  4 phần tử 
# sp001 đang nằm ở vị trí 0
# lấy sai vì sai định vị 
# phần tử áo polo đang nằm ở vị trí 1
# dòng gây lỗi vì trong python ko dùng length mà dùng len
# muốn đếm số phần tử dùng len()
# dòng không hợp lệ vì trong tuple không chỉnh sửa trực tiếp được nên cần chuyển sang dạng list rồi đổi lại tuple
# tuple không sửa trực tiếp được 
# muốn cập nhật cần chuyển sang list ,sửa xong lại chyển về tuple
# sửa code

# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán

temp=list(product_info)
temp[3]=279000
product_info=tuple(temp)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)