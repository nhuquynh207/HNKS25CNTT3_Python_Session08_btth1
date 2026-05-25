# Input

# Người dùng nhập dữ liệu từ bàn phím thông qua menu:

# Lựa chọn menu: kiểu chuỗi → kiểm tra có phải số nguyên từ 1 → 5 hay không
# Tên tài khoản TikTok: chuỗi
# Tiêu đề video: chuỗi
# Mô tả video: chuỗi
# Danh sách hashtag: chuỗi, các hashtag cách nhau bởi dấu phẩy
# Hashtag cần kiểm tra: chuỗi
# Từ khóa cần tìm và thay thế: chuỗi
# Output

# Hệ thống hiển thị:

# Thông tin video đã chuẩn hóa
# Thống kê mô tả video
# Danh sách hashtag
# Kết quả kiểm tra hashtag
# Mô tả sau khi thay thế từ khóa
# Thông báo lỗi nếu dữ liệu không hợp lệ

# Lặp vô hạn:
#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu lựa chọn không phải số:
#         Báo lỗi
#         Tiếp tục

#     Chuyển lựa chọn sang int

#     Nếu lựa chọn không nằm trong 1-5:
#         Báo lỗi
#         Tiếp tục

#     Nếu chọn 1:
#         Nhập thông tin video
#         Kiểm tra dữ liệu rỗng
#         Chuẩn hóa dữ liệu
#         Hiển thị thống kê

#     Nếu chọn 2:
#         Nhập tên tài khoản
#         Chuẩn hóa tài khoản
#         Hiển thị kết quả

#     Nếu chọn 3:
#         Nhập hashtag
#         Kiểm tra hợp lệ
#         Nếu hợp lệ:
#             Thêm vào danh sách hashtag
#         Ngược lại:
#             Báo lỗi cụ thể

#     Nếu chọn 4:
#         Nhập từ khóa tìm kiếm
#         Nhập từ khóa thay thế
#         Kiểm tra từ khóa có tồn tại
#         Nếu có:
#             Thay thế
#             Hiển thị mô tả mới
#             Hiển thị số lần xuất hiện
#         Ngược lại:
#             Báo không tìm thấy

#     Nếu chọn 5:
#         Thoát chương trình
#         Kết thúc

video_description = ""
hashtags = ""
while True:

    print("\n" + "=" * 40)
    print("HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK")
    print("=" * 40)
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp lệ của hashtag")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    print("=" * 40)

    choice = input("> Mời bạn chọn chức năng (1-5): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    match choice:
        case "1":

            print("\n--- NHẬP THÔNG TIN VIDEO ---")

            account_name = input("Nhập tên tài khoản: ").strip()

            if account_name == "":
                print("Tên tài khoản không được rỗng")
                continue

            video_title = input("Nhập tiêu đề video: ").strip()

            video_description = input("Nhập mô tả video: ").strip()

            # Bẫy mô tả rỗng
            if video_description == "":
                print("Mô tả video không được rỗng")
                continue

            hashtags = input("Nhập hashtag (cách nhau dấu phẩy): ").strip()

            normalized_account = account_name.strip()

            normalized_title = video_title.title()

            normalized_description = (video_description.strip())

            normalized_hashtags = hashtags.replace(", ",",")

            description_length = len(normalized_description)
            word_count = len(normalized_description.split())
            hashtag_count = len(normalized_hashtags.split(","))

            print("\n--- BÁO CÁO THỐNG KÊ ---")
            print("Tên tài khoản:",normalized_account)

            print("Tiêu đề chuẩn hóa:",normalized_title)
            print("Mô tả video:",normalized_description)

            print("Độ dài mô tả:",description_length)
            print("Số lượng từ:", word_count)
            print("Danh sách hashtag:",normalized_hashtags)
            print("Số lượng hashtag:",hashtag_count)
            print("Mô tả chữ thường:",normalized_description.lower())
            print("Mô tả chữ hoa:",normalized_description.upper())
        case "2":

            print("\n--- CHUẨN HÓA TÀI KHOẢN ---")

            account = input("Nhập tên tài khoản: ").strip()

            if account == "":
                print("Tên tài khoản không được rỗng")
                continue

            normalized_account = ("@" + account.lower())
            print("Tài khoản ban đầu:",account)
            print("Tài khoản chuẩn hóa:",normalized_account)
        case "3":

            print("\n--- KIỂM TRA HASHTAG ---")

            hashtag = input("Nhập hashtag: ").strip()


            if hashtag == "":
                print("Hashtag không được rỗng")
            elif not hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng ký tự #")

            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")

            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng" )
            else:
                valid = True
                for char in hashtag[1:]:

                    if not (char.isalnum()or char == "_"):
                        valid = False

                if valid:
                    print("Hashtag hợp lệ")
                    if hashtags == "":
                        hashtags = hashtag
                    else:
                        hashtags = (hashtags + "," + hashtag)

                    print("Danh sách hashtag hiện tại:")

                    print(hashtags)

                else:
                    print("Hashtag chỉ chứa chữ,số hoặc dấu gạch dưới")
        case "4":

            print("\n--- TÌM KIẾM VÀ THAY THẾ ---")
            if video_description.strip() == "":
                print("Chưa có mô tả video")
                continue

            search_keyword = input("Nhập từ khóa cần tìm: ").strip()

            replace_keyword = input("Nhập từ khóa thay thế: ").strip()
            if search_keyword in video_description:
                count = video_description.count(search_keyword)
                new_description = (video_description.replace(search_keyword,replace_keyword))
                print("\nMô tả sau khi thay thế:")
                print(new_description)
                print("Số lần xuất hiện:",count)
            
                video_description = (new_description)
            else:
                print("Không tìm thấy từ khóa")
        case "5":

            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn phải từ 1 đến 5")