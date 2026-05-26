def chuc_nang_1():
    username = input("Nhập tên tài khoản: ").strip()
    if not username:
        print("Tên tài khoản không được rỗng")
        return
    title = input("Nhập tiêu đề video: ").strip().title()
    description = input("Nhập mô tả video: ").strip()
    if not description:
        print("Mô tả video không được rỗng")
        return
    hashtags = [h.strip() for h in input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ").split(",")]

    print("Tên tài khoản:", username)
    print("Tiêu đề:", title)
    print("Mô tả:", description)
    print("Độ dài mô tả:", len(description))
    print("Số lượng từ trong mô tả:", len(description.split()))
    print("Danh sách hashtag:", hashtags)
    print("Số lượng hashtag:", len(hashtags))
    print("Mô tả chữ thường:", description.lower())
    print("Mô tả chữ hoa:", description.upper())


def chuc_nang_2():
    username = input("Nhập tên tài khoản: ").strip()
    if not username:
        print("Tên tài khoản không được rỗng")
        return
    print("Tên tài khoản ban đầu:", username)
    print("Tên tài khoản chuẩn hóa:", "@" + username.lower())


def chuc_nang_3():
    hashtag = input("Nhập hashtag: ").strip()
    if not hashtag:
        print("Hashtag không được rỗng")
        return
    if not hashtag.startswith("#"):
        print("Hashtag phải bắt đầu bằng #")
        return
    if " " in hashtag:
        print("Hashtag không được chứa khoảng trắng")
        return
    if len(hashtag) < 2:
        print("Hashtag phải có ít nhất 2 ký tự")
        return
    if not all(c.isalnum() or c == "_" for c in hashtag[1:]):
        print("Hashtag chỉ được chứa chữ cái, số hoặc _")
        return
    print("Hashtag hợp lệ")


def chuc_nang_4():
    description = input("Nhập mô tả video: ").strip()
    if not description:
        print("Mô tả video không được rỗng")
        return
    keyword = input("Nhập từ khóa cần tìm: ")
    replacement = input("Nhập từ khóa thay thế: ")
    count = description.count(keyword)
    if count == 0:
        print("Không tìm thấy từ khóa trong mô tả")
    else:
        new_description = description.replace(keyword, replacement)
        print("Mô tả sau khi thay thế:", new_description)
        print("Số lần xuất hiện:", count)


def menu():
    while True:
        print("\n--- HỆ THỐNG KIỂM DUYỆT VIDEO TIKTOK ---")
        print("1. Nhập dữ liệu và xem báo cáo thống kê")
        print("2. Chuẩn hóa tên tài khoản TikTok")
        print("3. Kiểm tra hashtag hợp lệ")
        print("4. Tìm kiếm và thay thế từ khóa trong mô tả video")
        print("5. Thoát chương trình")
        choice = input("Nhập lựa chọn (1-5): ")
        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")
            continue
        choice = int(choice)
        if choice == 1:
            chuc_nang_1()
        elif choice == 2:
            chuc_nang_2()
        elif choice == 3:
            chuc_nang_3()
        elif choice == 4:
            chuc_nang_4()
        elif choice == 5:
            print("Thoát chương trình")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")


menu()
