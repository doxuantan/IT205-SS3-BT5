print('==== KIOSK HR: CẬP NHẬT HỒ SƠ VÀ ĐÁNH GIÁ KPI ===\n')
choose = 'y'
while choose == 'y':
    print('Nhập thông tin nhân viên')
    id_employee = input('1. Nhập id nhân viên: ')
    name = input('2. Nhập tên nhân viên: ')
    salary = 0
    while salary <= 0:
        salary = float(input('3. Nhập mức lương của nhân viên: '))
        if salary <= 0:
            print('[LỖI]: lương không thể là số âm hoặc bằng 0. vui lòng nhập lại')
    score = 0
    result = ''
    while score < 1 or score > 5:
        score = float(input('4. Nhập điểm KPI: '))
        result = '[LỖI]: điểm kpi phải nằm trong khoảng từ 1.0 đến 5.0!' if ((score < 1) or (score > 5)) else 'KPI HỢP LỆ'
        print(result)
    enter_year_performance = 0
    while enter_year_performance <= 0:
        enter_year_performance = int(input('4. Nhập năm kinh nghiệm: '))
    print()
    print('=== E-PROFILE CẬP NHẬT ===')
    print(f'- ID: {id_employee}')
    print(f'- Name: {name}')
    print(f'- KPI SCORE: {score}/5.0')
    print(f'- EXPERIENCE: {enter_year_performance} years')
    print()
    print('=== IT SYSTEM LOG ===')
    print(f'EMLOYEE_ID: {type(id_employee)}')
    print(f'EMLOYEE_NAME: {type(name)}')
    print(f'Salary: {type(salary)}')
    print(f'ENTER YEARS: {type(enter_year_performance)}')

    choose = input('BẠN CÓ MUỐN NHẬP THÊM NHÂN SỰ (y/n)?: ')
    if choose == 'n':
        print('ĐANG TẮT KIOSK.. TẠM BIỆT')