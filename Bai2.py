# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}


"""
1 Các key là:"employee_id""full_name""department" "status"
2 Vì dictionary truy cập dữ liệu bằng key, không phải bằng index.
3 Không.
4 employee_id = employee["employee_id"]
5 Trong dictionary không có key "name".
6 Key đúng là: "full_name"
7 Dòng này không cập nhật key "status".
8 employee["status"] = "official"
9 append() chỉ dùng cho list.
10 Dictionary không hỗ trợ append().
11 employee["base_salary"] = 15000000
12 Trong dictionary không có key "team".
13 Key đúng là:"department"

"""
employee_id = employee["employee_id"]

full_name = employee["full_name"]

employee["status"] = "official"

employee["base_salary"] = 15000000

del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)