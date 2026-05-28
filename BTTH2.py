"""
1. Phân tích và thiết kế giải pháp
a. Input / Output
Input

Người dùng nhập:

Lựa chọn menu
Tên bài hát
Vị trí chèn/xóa (index)
Output

Hệ thống hiển thị:

Danh sách bài hát
Thông báo thêm/xóa thành công
Danh sách đã sắp xếp
3 bài hát đầu tiên
Thông báo lỗi nếu dữ liệu không hợp lệ
b. Đề xuất giải pháp
Cấu trúc dữ liệu

Dùng List để lưu playlist:

playlist = []

Ví dụ:

playlist = ["See You Again", "Perfect", "Shape Of You"]
Các phương thức List sử dụng
append() → thêm cuối danh sách
insert() → chèn theo vị trí
remove() → xóa theo tên
pop() → xóa theo vị trí
sort() → sắp xếp A-Z
len() → lấy số lượng bài hát
Xử lý menu
Dùng while True
Kiểm tra lựa chọn hợp lệ bằng isdigit()
c. Pseudocode
Lặp vô hạn:
    Hiển thị menu
    Nhập lựa chọn

    Nếu chọn 1:
        Hiển thị menu thêm bài hát
        Nếu chọn thêm cuối:
            append()
        Nếu chọn chèn:
            insert()

    Nếu chọn 2:
        Hiển thị playlist

    Nếu chọn 3:
        Hiển thị menu xóa
        Xóa theo tên hoặc vị trí

    Nếu chọn 4:
        Hiển thị menu sắp xếp/trích xuất
        sort() hoặc lấy 3 bài đầu

    Nếu chọn 5:
        Thoát chương trình
"""

playlist = []

while True:
    print("\n===== PLAYLIST MENU =====")
    print("1. Them bai hat")
    print("2. Xem danh sach phat")
    print("3. Xoa bai hat")
    print("4. Sap xep va trich xuat")
    print("5. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":
        print("\n1. Them vao cuoi danh sach")
        print("2. Chen vao vi tri bat ky")

        sub_choice = input("Nhap lua chon: ")

        if sub_choice == "1":
            song_name = input("Nhap ten bai hat: ")

            playlist.append(song_name)

            print("Them bai hat thanh cong.")
            print("So bai hat hien tai:", len(playlist))

        elif sub_choice == "2":
            song_name = input("Nhap ten bai hat: ")
            index = input("Nhap vi tri chen: ")

            if index.isdigit():
                index = int(index)

                if index >= 0 and index <= len(playlist):
                    playlist.insert(index, song_name)

                    print("Chen bai hat thanh cong.")
                    print("So bai hat hien tai:", len(playlist))

                else:
                    print("Vi tri khong hop le.")

            else:
                print("Lua chon khong hop le, vui long nhap so nguyen")

        else:
            print("Lua chon khong hop le.")

    elif choice == "2":
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")

        else:
            print("\n===== DANH SACH PHAT =====")

            for i in range(len(playlist)):
                print(i + 1, ".", playlist[i])

    elif choice == "3":
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")

        else:
            print("\n1. Xoa theo ten bai hat")
            print("2. Xoa theo vi tri")

            sub_choice = input("Nhap lua chon: ")

            if sub_choice == "1":
                song_name = input("Nhap ten bai hat can xoa: ")

                if song_name in playlist:
                    playlist.remove(song_name)
                    print("Da xoa bai hat", song_name, "khoi danh sach")

                else:
                    print("Khong tim thay bai hat trong danh sach phat.")

            elif sub_choice == "2":
                index = input("Nhap vi tri can xoa: ")

                if index.isdigit():
                    index = int(index)

                    if index >= 0 and index < len(playlist):
                        removed_song = playlist.pop(index)

                        print("Da xoa bai hat", removed_song, "khoi danh sach")

                    else:
                        print("Vi tri khong hop le.")

                else:
                    print("Lua chon khong hop le, vui long nhap so nguyen")

            else:
                print("Lua chon khong hop le.")

    elif choice == "4":
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")

        else:
            print("\n1. Sap xep A-Z")
            print("2. Nghe thu 3 bai hat dau")

            sub_choice = input("Nhap lua chon: ")

            if sub_choice == "1":
                playlist.sort()

                print("\nDanh sach sau khi sap xep:")

                for song in playlist:
                    print(song)

            elif sub_choice == "2":
                print("\n3 bai hat dau tien:")

                for song in playlist[:3]:
                    print(song)

            else:
                print("Lua chon khong hop le.")

    elif choice == "5":
        print("Cam on ban da su dung dich vu. Tam biet!")
        break

    else:
        print("Lua chon khong hop le, vui long nhap so nguyen")