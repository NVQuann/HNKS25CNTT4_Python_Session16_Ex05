# PHÂN TÍCH THIẾT KẾ
# display_dashboard(): hiển thị danh sách bệnh nhân
# admit_patient(): tiếp nhận ca cấp cứu mới
# update_vitals(): cập nhật nhịp tim hoặc nhiệt độ
# trigger_red_alert(): lọc bệnh nhân nguy kịch
# discharge_patient(): xóa hồ sơ bệnh nhân
# find_patient_index(): trả về vị trí bệnh nhân hoặc -1
# extract_vital_value(): tách phần số từ HR/TEMP
# String dùng để lưu hồ sơ, xử lý bằng split(), join(), strip()
# upper(), title(), replace(), startswith()
# List dùng để lưu danh sách bệnh nhân cấp cứu

er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]


def find_patient_index(patients, er_id):
    er_id = er_id.strip().upper()

    for i in range(len(patients)):
        if patients[i].startswith(er_id + "|"):
            return i

    return -1

def extract_vital_value(vital_string):
    return float(vital_string.split(":")[1])


def is_valid_number(value):
    value = value.strip()
    if value.replace(".", "", 1).isdigit():
        return True
    return False


def display_dashboard(patients):
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    print("--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------")

    for i in range(len(patients)):
        data = patients[i].split("|")

        hr = data[2].split(":")[1]
        temp = data[3].split(":")[1]

        print(f"{i + 1}. [{data[0]}] {data[1]} | Nhịp tim: {hr} bpm | Nhiệt độ: {temp} °C")
    print("------------------------------------------------------------")

def admit_patient(patients):
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")

    er_id = input("Nhập mã ER: ").strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return

    if find_patient_index(patients, er_id) != -1:
        print("\nMã ca cấp cứu đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip()

    if len(name) == 0:
        print("\nTên bệnh nhân không được để trống!")
        return

    name = name.title()

    while True:
        hr = input("Nhập nhịp tim HR: ").strip()

        if is_valid_number(hr) and float(hr) > 0:
            break

        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")

    while True:
        temp = input("Nhập nhiệt độ TEMP: ").strip()

        if is_valid_number(temp) and float(temp) >= 36.5:
            break

        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")

    record = "|".join([
        er_id,
        name,
        "HR:" + hr,
        "TEMP:" + temp
    ])

    patients.append(record)

    print("Tiếp nhận ca cấp cứu mới thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(record)

def update_vitals(patients):
    print("--- CẬP NHẬT LẠI SINH HIỆU ---")
    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()
    index = find_patient_index(patients, er_id)
    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    data = patients[index].split("|")

    print(f"Tìm thấy bệnh nhân: {data[1]}")
    print(f"Sinh hiệu hiện tại: {data[2]} | {data[3]}")

    print("Bạn muốn cập nhật:")
    print("1. Nhịp tim HR")
    print("2. Nhiệt độ TEMP")

    choice = input("Chọn loại sinh hiệu: ").strip()

    if choice == "1":
        hr = input("Nhập nhịp tim mới: ").strip()

        if not is_valid_number(hr) or float(hr) <= 0:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            return

        data[2] = "HR:" + hr
        patients[index] = "|".join(data)

        print("Cập nhật nhịp tim thành công!")

    elif choice == "2":
        temp = input("Nhập nhiệt độ mới: ").strip()

        if not is_valid_number(temp) or float(temp) < 36.5:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            return

        data[3] = "TEMP:" + temp
        patients[index] = "|".join(data)

        print("Cập nhật nhiệt độ thành công!")

    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")


def trigger_red_alert(patients):
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return
    danger_count = 0

    print("!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")

    for patient in patients:
        data = patient.split("|")

        hr = extract_vital_value(data[2])
        temp = extract_vital_value(data[3])

        if hr > 100 or temp >= 39.0:
            danger_count += 1

            print(f"{danger_count}. [{data[0]}] {data[1]} | HR: {int(hr)} bpm | TEMP: {temp} °C | CẦN XỬ LÝ KHẨN CẤP")

    if danger_count == 0:
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
    else:
        print("-----------------------------------------------------")
        print(f"Tổng số ca nguy kịch: {danger_count}")


def discharge_patient(patients):
    print("--- XUẤT VIỆN / CHUYỂN KHOA ---")

    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    data = patients[index].split("|")

    patients.pop(index)

    print(f"Đã chuyển khoa thành công cho bệnh nhân {data[1]}!")


def main():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
        print("1. Bảng theo dõi bệnh nhân")
        print("2. Tiếp nhận ca cấp cứu mới")
        print("3. Cập nhật lại sinh hiệu")
        print("4. BÁO ĐỘNG ĐỎ - Lọc bệnh nhân nguy kịch")
        print("5. Xuất viện / Chuyển khoa")
        print("6. Thoát chương trình")
        print("=================================================")
        choice = input("Chọn chức năng (1-6): ").strip()
        match choice:
            case "1":
                display_dashboard(er_patients)
            case "2":
                admit_patient(er_patients)
            case "3":
                update_vitals(er_patients)
            case "4":
                trigger_red_alert(er_patients)
            case "5":
                discharge_patient(er_patients)
            case "6":
                print("Kết thúc ca trực. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 6!")

main()