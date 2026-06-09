logistics_list  = [
    {
        'id': 'XE001',
        'bien_so': '29C-12345',
        'name': 'Tài A',
        'dinh_muc': 12,
        'kilomiter': 500,
        'lit': 65,
        'chi_so': 5.0,
        'status': 'Tieu hao cao'
    },
]


def display_list(logistics_list):
    if not logistics_list:
        print("Danh sách xe hiện tại đang trống!")
    else:
        print("--- THÔNG TIN QUẢN LÝ XE ---")
        print(f"{'MÃ':<5} | {'Biển số (Tài xế)':<17} | {'Định mức':<8} | {'Số km chạy':<8} | {'Nhiên liệu tiêu thụ':<15} | {'Chênh lệch':<10} | {'Trạng thái':<15}")
        print("-"*100)
        for vehicle in logistics_list:
            print(f"{vehicle['id']:<5} | {vehicle['bien_so']}({vehicle['name']}) | {vehicle['dinh_muc']:<8} | {vehicle['kilomiter']:<10} | {vehicle['lit']:<19} | {vehicle['chi_so']:<10} | {vehicle['status']}")
        print("-"*100)



# case 2
def status_vehicle(chi_so):
    if chi_so < 0:
        return 'Tiết kiệm'
    elif chi_so < 2:
        return 'Tiêu chuẩn'
    elif chi_so < 8:
        return 'Tiêu hao cao'
    else:
        return 'Quá tải/ Thất thoát'
    


def add_vehicle_list(logistics_list):
    id = input("Nhập MÃ cần thêm: ").strip().upper()
    while id == '':
        id = input("Mã không được để trống! Vui lòng nhập lại: ").strip().upper()

    for vehicle in logistics_list:
        if id == vehicle['id']:
            print("MÃ bạn nhập đã TỒN TẠI!")
            return
        
    bien_so = input("Nhập biển số xe: ").strip().upper()
    while bien_so == '':
        bien_so = input("Biển số xe không được để trống! Vui lòng nhập lại Biển Số: ").strip().upper()

    name = input("Nhập tên tài xế: ").strip().title()
    while name == '':
        name = input("Tên tài xế không được để trống! Vui lòng nhập lại TÊN: ").strip().title()

    dinh_muc = input("Nhập đinh mức lý thuyết: ").strip()
    while dinh_muc == '' or not dinh_muc.isdigit() or int(dinh_muc) < 0:
        dinh_muc = input("Đinh mức nhập không hợp lệ! Vui lòng nhập lại: ").strip()
    dinh_muc = int(dinh_muc)

    kilomiter = input("Nhập số km đã di chuyển: ").strip()
    while kilomiter == '' or not kilomiter.isdigit() or (int(kilomiter) < 0):
        kilomiter = input("KM nhập không hợp lệ! Vui lòng nhập lại: ").strip()
    kilomiter = int(kilomiter)


    lit = input("Tổng số nhiên liệu tiêu thụ thực tế: ").strip()
    while lit == '' or not lit.isdigit() or int(lit) < 0 :
        lit = input("Tổng số nhiên liệu lý thuyết nhập không hợp lệ! Vui lòng nhập lại: ").strip()
    lit = int(lit)

    tieu_thu_ly_thuyet = (dinh_muc * kilomiter) / 100

    chi_so = lit - tieu_thu_ly_thuyet

    status = status_vehicle(chi_so)

    new_vehicle = {
        'id': id,
        'bien_so': bien_so,
        'name': name,
        'dinh_muc': dinh_muc,
        'kilomiter': kilomiter,
        'lit': lit,
        'chi_so': chi_so,
        'status': status
    }

    logistics_list.append(new_vehicle)
    print("Thêm thành công!")



def update_vehicle(logistics_list):
    id = input("Nhập MÃ cần thêm: ").strip().upper()
    while id == '':
        id = input("Mã không được để trống! Vui lòng nhập lại: ").strip().upper()
    
    found = False
    for vehicle in logistics_list:
        if id == vehicle['id']:
            found = True
            dinh_muc = input("Nhập đinh mức lý thuyết: ").strip()
            while dinh_muc == '' or not dinh_muc.isdigit() or int(dinh_muc) < 0:
                dinh_muc = input("Đinh mức nhập không hợp lệ! Vui lòng nhập lại: ").strip()
            dinh_muc = int(dinh_muc)

            kilomiter = input("Nhập số km đã di chuyển: ").strip()
            while kilomiter == '' or not kilomiter.isdigit() or (int(kilomiter) < 0):
                kilomiter = input("KM nhập không hợp lệ! Vui lòng nhập lại: ").strip()
            kilomiter = int(kilomiter)

            lit = input("Tổng số nhiên liệu tiêu thụ thực tế: ").strip()
            while lit == '' or not lit.isdigit() or int(lit) < 0 :
                lit = input("Tổng số nhiên liệu lý thuyết nhập không hợp lệ! Vui lòng nhập lại: ").strip()
            lit = int(lit)

            tieu_thu_ly_thuyet = (dinh_muc * kilomiter) / 100

            chi_so = lit - tieu_thu_ly_thuyet

            status = status_vehicle(chi_so)

            vehicle['dinh_muc'] = dinh_muc
            vehicle['kilomiter'] = kilomiter
            vehicle['lit'] = lit
            vehicle['chi_so'] = chi_so
            vehicle['status'] = status

    if not found:
        print("[Lỗi]: Không tìm thấy MÃ bạn vừa nhập!")
            


def delete_vehicle(logistics_list):
    id = input("Nhập MÃ cần XÓA: ").strip().upper()
    while id == '':
        id = input("Mã không được để trống! Vui lòng nhập lại: ").strip().upper()
    
    found = False
    for vehicle in logistics_list:
        if id == vehicle['id']:
            found = True
            while True:
                check = input("Bạn có muốn xóa phương tiện này khỏi xe đội hay không? (Y/N): ").strip().lower()
                match check:
                    case 'y':
                        logistics_list.remove(vehicle)
                        print(f"Đã xóa thành công MÃ {id} của xe ra khỏi đội!")
                        return
                    case 'n':
                        print("Đã hủy thao tác!")
                        return
                    case _:
                        print("[Lỗi]: Lựa chọn không hợp lệ! Vui lòng nhập (Y/N) ")
        break
    if not found:
        print(f"Không tìm thấy MÃ xe {id} bạn vừa nhập!")

                

def search_vehicle(logistics_list):
    search_input = input("Nhập MÃ hoặc Biển số (Tên tài xế) cần tìm:  ").strip().upper()
    while search_input == '':
        search_input = input("không được để trống! Vui lòng nhập lại: ").strip().upper()
    
    found = False
    
    for vehicle in logistics_list:
        if search_input == vehicle['id'] or (search_input in vehicle['bien_so']) or (search_input in vehicle['name']):
            found = True
            print(f"{vehicle['id']:<5} | {vehicle['bien_so']}({vehicle['name']}) | {vehicle['dinh_muc']:<8} | {vehicle['kilomiter']:<10} | {vehicle['lit']:<19} | {vehicle['chi_so']:<10} | {vehicle['status']}")
    print("-"*100)

    if not found:
        print(f"Không tìm thấy từ khóa '{search_input}' bạn vừa nhập trong danh sách!")


def thong_ke(logistics_list):
    count_tiet_kiem = 0
    count_tieu_chuan = 0
    count_hao_cao = 0
    count_qua_tai = 0

    for vehicle in logistics_list:
        if vehicle['status'] == 'Tiết kiệm':
            count_tiet_kiem += 1
        elif vehicle['status'] == 'Tiêu chuẩn':
            count_tieu_chuan += 1
        elif vehicle['status'] == 'Tiêu hao cao':
            count_hao_cao += 1
        else:
            count_qua_tai += 1

    print("--- DANH SÁCH THỐNG KÊ ---")
    print(f"- Tiết kiệm: {count_tiet_kiem}")
    print(f"- Tiêu chuẩn: {count_tieu_chuan}")
    print(f"- Tiêu hao cao: {count_hao_cao}")
    print(f"- Quá tải/ Thất Thoát: {count_qua_tai}")
    print("-"*30)


def phan_loai(logistics_list):
    count_tiet_kiem = 0
    count_tieu_chuan = 0
    count_hao_cao = 0
    count_qua_tai = 0

    for vehicle in logistics_list:
        if vehicle['status'] == 'Tiết kiệm':
            count_tiet_kiem += 1
        elif vehicle['status'] == 'Tiêu chuẩn':
            count_tieu_chuan += 1
        elif vehicle['status'] == 'Tiêu hao cao':
            count_hao_cao += 1
        else:
            count_qua_tai += 1

    print("--- DANH SÁCH THỐNG KÊ ---")
    print(f"- Tiết kiệm: {count_tiet_kiem} ({count_tiet_kiem/len(logistics_list)*100}%)")
    print(f"- Tiêu chuẩn: {count_tieu_chuan} ({count_tieu_chuan/len(logistics_list)*100}%)")
    print(f"- Tiêu hao cao: {count_hao_cao} ({count_hao_cao/len(logistics_list)*100}%)")
    print(f"- Quá tải/ Thất Thoát: {count_qua_tai} ({count_qua_tai/len(logistics_list)*100}%)")
    print("-"*30)


while True:
    choice = input(f"""
    {'-'*50}
            HỆ THỐNG QUẢN LÝ XE
    {'-'*50}
    1. Hiển thị danh sách đội xe
    2. Bổ sung xe mới vào đội
    3. Cập nhật nhật ký hành trình
    4. Xóa xe khỏi đội quản lý
    5. Tìm kiếm phương tiện
    6. Thống kê hiệu suất hạm đội
    7. Phân loại hiệu suất tự động
    8. Thoát chương trình
    {'-'*50}
    >> Mời bạn nhập lựa chọn: """)

    match choice:
        case '1':
            display_list(logistics_list)
        case '2':
            add_vehicle_list(logistics_list)
        case '3':
            update_vehicle(logistics_list)
        case '4':
            delete_vehicle(logistics_list)
        case '5':
            search_vehicle(logistics_list)
        case '6':
            thong_ke(logistics_list)
        case '7':
            phan_loai(logistics_list)
        case '8':
            print("Cảm ơn bạn đã sử dụng dịch vụ!")
            print("Hệ thống đang đăng xuất...")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại (1-8): ")