# 1. dòng lệnh raw_diagnosis.strip() vs raw_diagnosis vì: trong python chuỗi có tính bất biến không thay đổi trực tiếp giá trị biến raw_diagnosis
# 2. để chuỗi mới được lưu thì sưa: 
# raw_diagnosis = raw_diagnosis.strip()
# raw_diagnosis = raw_diagnosis.title()

# 3. extend() hoạt động tách từng kí tự của chuỗi thành 1 danh sách.
# 4. ta dùng append() thay cho extend()

# sửa lỗi:

patient_diagnoses = ["Sốt Xuất Huyết"]

def add_diagnosis(raw_diagnosis, current_list):

    raw_diagnosis = raw_diagnosis.strip()
    raw_diagnosis = raw_diagnosis.title()

    current_list.append(raw_diagnosis)
    return current_list

new_diagnosis = "  viEm phE QUan  "

updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)