while True:
    num_employees = input('Nhập số lượng nhân viên: ')

    if not num_employees.isdigit():
        print('Lỗi: Số lượng nhân viên nhập vào không hợp lệ')
    
    else:
        num_employees = int(num_employees)

        if num_employees > 0:
            break
        else: 
            print('Lỗi: Số lượng nhân viên không hợp lệ')
   
for employee_index in range (1, num_employees + 1):
    employee_name = input('Nhập tên nhân viên: ')
    working_days = int(input('Nhập số ngày công: '))

    if working_days < 0 or working_days > 22:
        print('Dữ liệu không hợp lệ')
        continue
    
    if working_days == 0:
        print('Nhân viên nghỉ toàn bộ tháng')

    print('Biểu đồ ngày làm việc')

    for row in range (1):
        for star in range(working_days):
            print('*', end="")
        print()

    if working_days >= 18:
        print('Làm việc chăm chỉ')
    elif working_days < 10:
        print('Làm việc rất ít')
    else:
        print('Làm việc bình thường')