from datetime import datetime
danh_sach_benh_nhan = []

so_thu_tu = 0

while True:
    print("\n nhap thong tin benh nhan")
    name_benh_nhan = str(input("nhap ten benh nhan: ")).strip()
    sex = str(input("nhap gioi tinh benh nhan: ")).strip()
    nam_sinh = int(input("nhap nam sinh benh nhan: "))
    so_dien_thoai = str(input("nhap so dien thoai benh nhan: ")).strip()
    email = str(input("nhap email: ")).strip()
    Trieu_chung = str(input("nhap trieu chung cua benh nhan: ")).strip()
    Chi_phi_kham = float(input("nhap chi phi kham: "))

    so_thu_tu += 1
    nam_nay = datetime.now().year 
    ma_benh_nhan = f"BN{nam_nay}{so_thu_tu:04d}" #BN20260001
    benh_nhan = {
    "ma_benh_nhan":ma_benh_nhan,
    "name_benh_nhan":name_benh_nhan,
    "sex":sex, 
    "nam_sinh":nam_sinh,
    "so_dien_thoai":so_dien_thoai,
    "email":email,
    "Trieu_chung":Trieu_chung,
    "Chi_phi_kham":Chi_phi_kham,
}
    danh_sach_benh_nhan.append(benh_nhan)

    print("     --- THE BENH NHAN --- ")
    print("Ma benh nhan   :", ma_benh_nhan, type(ma_benh_nhan))
    print("Ten benh nhan  :", name_benh_nhan, type(name_benh_nhan))
    print("Gioi tinh      :", sex, type(sex))
    print("Nam sinh      :", nam_sinh, type(nam_sinh))
    print("So dien thoai  :", so_dien_thoai, type(so_dien_thoai))
    print("Email          :", email, type(email))
    print("Trieu chung    :", Trieu_chung, type(Trieu_chung))
    print("Chi phi kham   :", Chi_phi_kham)
    print(nam_nay)

    tiep_tuc = input("\nban co muon nhap them benh nhan khong? (y/n): ").strip().lower()
    if tiep_tuc != "y":
     break

    print(f"\nTong so benh nhan da luu trong danh sach: {len(danh_sach_benh_nhan)}")
for bn in danh_sach_benh_nhan:
    print(f"       Mã bệnh nhân    |     Tên bệnh nhân      |  Giới tính  |     Năm Sinh     |     Số điện thoại      |         Email        |     Triệu Chứng     |     Chi Phí Khám    ")
    print(f"- {bn['ma_benh_nhan']} | {bn['name_benh_nhan']} | {bn['sex']} | {bn['nam_sinh']} | {bn['so_dien_thoai']}  |    {bn['email']}     | {bn['Trieu_chung']} | {bn['Chi_phi_kham']}")