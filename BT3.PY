raw_data = "emp-001, nguyen van a, it, 098.123.4567 ; emp-002, Tran thi b, hr, 091234abcd ; emp-003, le van c, marketing, 0901112222"

cleaned_employees = []

if raw_data:
    emp_list = raw_data.split(';')
    for emp in emp_list:
        fields = emp.split(',')
        if len(fields) == 4:
            emp_id = fields[0].strip().upper()
            name = fields[1].strip().title()
            dept = fields[2].strip().upper()
            phone = fields[3].strip()
            phone = phone.replace('.', '')
            
            if phone.isdigit():
                if len(phone) >= 6:
                    phone = "******" + phone[6:]
                else:
                    phone = "******"
            else:
                phone = "Invalid Format"
                
            cleaned_employees.append({
                'id': emp_id,
                'name': name,
                'dept': dept,
                'phone': phone
            })

while True:
    print("\n" + "="*35)
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("="*35)
    
    choice_input = input("Vui lòng chọn chức năng (1-4): ").strip()
    
    if not choice_input.isdigit():
        print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    choice = int(choice_input)
    
    if choice < 1 or choice > 4:
        print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:
        print("\n--- DỮ LIỆU GỐC ---")
        print(raw_data)

    elif choice == 2:
        print("\n--- BÁO CÁO DỮ LIỆU NHÂN SỰ ---")
        print(f"{'ID':<10} | {'HỌ VÀ TÊN':<20} | {'PHÒNG BAN':<10} | {'SỐ ĐIỆN THOẠI':<15}")
        print("-" * 65)
        for emp in cleaned_employees:
            print(f"{emp['id']:<10} | {emp['name']:<20} | {emp['dept']:<10} | {emp['phone']:<15}")

    elif choice == 3:
        search_id = input("\nNhập mã nhân viên cần tìm: ")
        search_id_cleaned = search_id.strip().upper()
        found = False
        for emp in cleaned_employees:
            if emp['id'] == search_id_cleaned:
                print("\n--- THÔNG TIN NHÂN VIÊN ---")
                print(f"ID           : {emp['id']}")
                print(f"Họ và Tên    : {emp['name']}")
                print(f"Phòng Ban    : {emp['dept']}")
                print(f"Số Điện Thoại: {emp['phone']}")
                found = True
                break
                
        if not found:
            print(f"Không tìm thấy nhân viên với ID: '{search_id}'")

    elif choice == 4:
        print("Thoát chương trình. Tạm biệt!")
        break
