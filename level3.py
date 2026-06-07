def validate_gender(gender_input):
    g = gender_input.strip().lower()
    if g == "nam" or g == "nu":
        return True
    return False

def find_patient_index(patient_list, patient_id):
    ma_chuan = patient_id.strip().upper()
    for i in range(len(patient_list)):
        if patient_list[i][0] == ma_chuan:
            return i
    return -1

def display_patients(patient_list):
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
    else:
        print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
        for i, bn in enumerate(patient_list, start=1):
            print(f"{i}. Mã: {bn[0]} | Tên: {bn[1]} | Giới tính: {bn[2]} | Bệnh: {bn[3]}")
    print() 

def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    while True:
        ma = input("Nhập mã bệnh nhân: ").strip()
        if ma == "":
            print("Mã bệnh nhân không được để trống!")
            continue
        ma = ma.upper()
        if find_patient_index(patient_list, ma) != -1:
            print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
            continue
        break

    while True:
        ten = input("Nhập tên bệnh nhân: ").strip()
        if ten == "":
            print("Tên bệnh nhân không được để trống!")
        else:
            break

    while True:
        gioi_tinh_raw = input("Nhập giới tính Nam/Nu: ").strip()
        if not validate_gender(gioi_tinh_raw):
            print("Giới tính không hợp lệ, vui lòng nhập lại!")
        else:
            gt = gioi_tinh_raw.strip().lower()
            if gt == "nam":
                gioi_tinh = "Nam"
            else:
                gioi_tinh = "Nu"
            break

    while True:
        benh = input("Nhập chẩn đoán bệnh: ").strip()
        if benh == "":
            print("Chẩn đoán bệnh không được để trống!")
        else:
            benh = benh.capitalize()
            break

    ten_chuan = ten.title()

    patient_list.append([ma, ten_chuan, gioi_tinh, benh])
    print("Tiếp nhận bệnh nhân thành công!\n")

def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    while True:
        ma = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
        if ma == "":
            print("Mã bệnh nhân không được để trống!")
        else:
            break
    
    vi_tri = find_patient_index(patient_list, ma)
    if vi_tri == -1:
        print(f"Không tìm thấy hồ sơ mang mã {ma.upper()}!\n")
        return
    
    bn = patient_list[vi_tri]
    print(f"Tìm thấy bệnh nhân: {bn[1]}")
    print(f"Chẩn đoán hiện tại: {bn[3]}")

    while True:
        benh_moi = input("Nhập chẩn đoán mới: ").strip()
        if benh_moi == "":
            print("Chẩn đoán bệnh không được để trống!")
        else:
            bn[3] = benh_moi.capitalize()
            print("Cập nhật chẩn đoán bệnh thành công!\n")
            break

def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    
    tu_khoa = input("Nhập từ khóa tên bệnh: ").strip()
    if tu_khoa == "":
        print("Từ khóa tìm kiếm không được để trống!\n")
        return
    
    tu_khoa = tu_khoa.lower()
    ket_qua = []
    for bn in patient_list:
        if tu_khoa in bn[3].lower():  
            ket_qua.append(bn)
    
    if len(ket_qua) == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        print("Kết quả tìm kiếm:")
        for i, bn in enumerate(ket_qua, start=1):
            print(f"{i}. Mã: {bn[0]} | Tên: {bn[1]} | Giới tính: {bn[2]} | Bệnh: {bn[3]}")
    
    print(f"Có tổng cộng {len(ket_qua)} bệnh nhân mắc bệnh liên quan đến '{tu_khoa}'.\n")


def main():
    danh_sach_bn = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]
    
    while True:
        print("===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("===========================================")
        
        lua_chon = input("Nhập lựa chọn của bạn: ").strip()

        match lua_chon:
            case "1":
                display_patients(danh_sach_bn)
            case "2":
                add_patient(danh_sach_bn)
            case "3":
                update_diagnosis(danh_sach_bn)
            case "4":
                search_by_disease(danh_sach_bn)
            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _: 
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!\n")

main()