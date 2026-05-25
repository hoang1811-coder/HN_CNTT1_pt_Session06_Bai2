# giải thích

""" 
Vì chuỗi (string) trong Python là immutable (bất biến) nên không thay đổi được 
kể cả các method strip , split , upper , title, ...

 """

# code đúng
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

name = student_name.strip().title()
code = student_code.strip().upper()
email = email.strip().lower()

# Hiển thị kết quả
print("Họ tên:",name)
print("Mã học viên:",code)
print("Email:", email)