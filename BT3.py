#  PHÂN TÍCH 
#  THIẾT KẾ
# GIẢI PHÁP
# 1. Phân tích Input/Output của các hàm Tên HàmTham Số Đầu Vào (Input)Dữ Liệu 
# (Output)Vai Trò / Nhiệm Vụvalidate_gender(gender_input)gender_input: Stringbool (True / False)
# Helper: Kiểm tra giới tính hợp lệ (chỉ nhận "nam" hoặc "nu" sau khi làm sạch)
# .find_patient_index(patient_list, patient_id)patient_list: List[List],
# patient_id: Stringint (Chỉ mục hoặc -1)Helper: Tìm vị trí bệnh nhân theo mã. 
# Phục vụ cho việc kiểm tra trùng lặp và cập nhật.display_patients(patient_list)
# patient_list: List[List]None (Chỉ in ra màn hình)
# Hiển thị danh sách bệnh nhân theo định dạng chuẩn hóa, có bắt lỗi danh sách rỗng
# .add_patient(patient_list)patient_list: List[List]None (Thay đổi trực tiếp list)
# Tiếp nhận bệnh nhân mới, chuẩn hóa chuỗi dữ liệu đầu vào và kiểm tra các bẫy dữ liệu (rỗng, trùng mã, sai giới tính)
# .update_diagnosis(patient_list)patient_list: List[List]None (Thay đổi trực tiếp list)Tìm kiếm bệnh nhân theo mã, cho phép cập nhật chẩn đoán mới sau khi đã chuẩn hóa
# .search_by_disease(patient_list)patient_list: List[List]None (Chỉ in ra màn hình)Tìm kiếm không phân biệt hoa/thường dựa trên toán tử in. Thống kê số lượng tìm thấy.

# Đề xuất giải pháp và Cơ chế bộ nhớ (Reference vs Value)
# Sự tương tác giữa String và List: Dữ liệu hệ thống là một cấu trúc mảng lồng mảng (List of Lists). Mỗi phần tử trong list lớn là một list con đại diện cho một bệnh nhân, và các thuộc tính của bệnh nhân đều là kiểu String. Các phương thức của String (.strip(), .lower(), .upper(), .title(), .capitalize()) đóng vai trò cốt lõi trong việc làm sạch dữ liệu trước khi nạp vào hoặc so sánh với List.

# Cơ chế truyền tham số (Mutable Reference): Trong Python, List là một đối tượng thay đổi được (mutable). Khi ta truyền patient_list vào các hàm như add_patient hoặc update_diagnosis, Python sẽ truyền tham chiếu (reference) tới vùng nhớ của list đó, chứ không sao chép thành một list mới (value). Do đó, mọi hành động như .append() hoặc thay đổi chỉ mục bên trong hàm sẽ trực tiếp thay đổi dữ liệu gốc ở ngoài vòng lặp while. Điều này giúp chương trình tối ưu bộ nhớ và đồng nhất dữ liệu

def validate_gender(gender_input):
    """
    Kiểm tra tính hợp lệ của giới tính.
    Chấp nhận 'nam' hoặc 'nu' (không phân biệt hoa thường, khoảng trắng).
    """
    clean_gender = gender_input.strip().lower()
    return clean_gender in ["nam", "nu"]


def find_patient_index(patient_list, patient_id):
    """
    Tìm chỉ mục của bệnh nhân trong danh sách theo Mã BN.
    Trả về index nếu tìm thấy, ngược lại trả về -1.
    """
    clean_id = patient_id.strip().upper()
    for index, patient in enumerate(patient_list):
        if patient[0] == clean_id:
            return index
    return -1


def normalize_title_case(name_input):
    """
    Chuẩn hóa tên theo định dạng Title Case, loại bỏ khoảng trắng thừa ở giữa.
    Ví dụ: "  le  van   cuong  " -> "Le Van Cuong"
    """
    words = name_input.strip().split()
    return " ".join([word.capitalize() for word in words])




def display_patients(patient_list):
    """Chức năng 1: Hiển thị danh sách bệnh nhân đang điều trị"""
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    
    for i, patient in enumerate(patient_list, 1):
        print(f"{i}. Mã: {patient[0]} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")


def add_patient(patient_list):
    """Chức năng 2: Tiếp nhận bệnh nhân mới với các bước chuẩn hóa và chặn lỗi"""
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
  
    raw_id = input("Nhập mã bệnh nhân: ")
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
    
    patient_id = raw_id.strip().upper()
    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return


    raw_name = input("Nhập tên bệnh nhân: ")
    if not raw_name.strip():
        print("Tên bệnh nhân không được để trống!")
        return
    patient_name = normalize_title_case(raw_name)


    raw_gender = input("Nhập giới tính Nam/Nu: ")
    while not validate_gender(raw_gender):
        print("\nGiới tính không hợp lệ, vui lòng nhập lại!")
        raw_gender = input("Nhập giới tính Nam/Nu: ")
    

    patient_gender = raw_gender.strip().lower().capitalize()

   
    raw_diagnosis = input("Nhập chẩn đoán bệnh: ")
    if not raw_diagnosis.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_diagnosis = raw_diagnosis.strip().capitalize()

    
    new_patient = [patient_id, patient_name, patient_gender, patient_diagnosis]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    """Chức năng 3: Cập nhật chẩn đoán bệnh theo Mã BN"""
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, raw_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {raw_id.strip().upper()}!")
        return

   
    current_patient = patient_list[index]
    print(f"Tìm thấy bệnh nhân: {current_patient[1]}")
    print(f"Chẩn đoán hiện tại: {current_patient[3]}")
    
    raw_new_diagnosis = input("Nhập chẩn đoán mới: ")
    if not raw_new_diagnosis.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return
        
  
    current_patient[3] = raw_new_diagnosis.strip().capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(patient_list):
    """Chức năng 4: Tìm kiếm và thống kê số lượng bệnh nhân theo tên bệnh"""
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ")
    
    if not keyword.strip():
        print("Từ khóa tìm kiếm không được để trống!")
        return

    clean_keyword = keyword.strip().lower()
    count = 0
    results = []

  
    for patient in patient_list:
        if clean_keyword in patient[3].lower():
            count += 1
            results.append(patient)

 
    if results:
        print("Kết quả tìm kiếm:")
        for i, patient in enumerate(results, 1):
            print(f"{i}. Mã: {patient[0]} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")
    else:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")




def main():

    patients = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("===========================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "1":
            display_patients(patients)
        elif choice == "2":
            add_patient(patients)
        elif choice == "3":
            update_diagnosis(patients)
        elif choice == "4":
            search_by_disease(patients)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


if __name__ == "__main__":
    main()