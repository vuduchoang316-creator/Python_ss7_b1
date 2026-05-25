# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại?
# Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# Vì sao email.lower() không làm email chuyển thành chữ thường?
# Muốn các phương thức xử lý chuỗi có hiệu lực, cần làm gì?


student_name = "  nguYen vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "
student_name.strip()
student_name. title()

student_code.strip()
student_code. upper()

email.strip()
email. lower()


print("Ho ten:", student_name)
print("Mã học vien:", student_code)
print("Email:", email)

# Phân tích : 
# student_name.strip() không làm thay7 đổi giá trị ban đầu vì strip() không làm thay đổi chuỗi gốc mà nó sẽ tạo ra một chuỗi mới 
# vì kết quả print ra là giá trị ban đầu chứ không phải giá trị đã được chỉnh sửa 
# Nguyễn do là vì các chức năng hàm như upper() hay7 lower() nó sễ trả về một chuỗi mới chứ không trực tiếp làm thay đổi chuỗi gốc mà khi gọi ra người ra gọi đến tên biến gốc nên sẽ không làm thay đổi trong trường hophw này 

# muốn thực hiện được ta chỉ cần tạo ra các biến mới , gán lại giá trị đó vào và gọi biến mới đó vào trong print hoặc thực hiện gọi trực tiếp trong print

# c0ode 

student_name = "  nguYen vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "



print("Ho ten:", student_name.strip().title())
print("Mã học vien:", student_code.strip().upper())
print("Email:", email.strip().lower())

