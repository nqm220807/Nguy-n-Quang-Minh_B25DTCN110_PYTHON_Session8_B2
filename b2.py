describe = ""

while True:
    print("""
    HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE
1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê
2. Chuẩn hóa tên shop
3. Kiểm tra mã giảm giá hợp lệ
4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm
5. Thoát chương trình
""")
    choice = int(input(">>> Mời bạn chọn chức năng (1-5): "))

    match choice:
        case 1:
            shop = input("Tên shop: ").strip()

            if shop == "":
                print("Tên shop không được bỏ trống")
                continue

            product_name = input("Tên sản phẩm: ").strip().title()

            describe = input("Mô tả sản phẩm: ").strip()

            if describe == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            category = input("Danh mục sản phẩm: ").strip().lower()

            keywords = input(
                "Danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy: "
            ).strip()

            lens_describe = len(describe)
            number_keywords = len(keywords.split(","))
            des_lower = describe.lower()
            des_upper = describe.upper()

            print(f"""
============ BÁO CÁO THỐNG KÊ ============

Tên shop: {shop}
Tên sản phẩm: {product_name}
Mô tả sản phẩm: {describe}
Độ dài mô tả: {lens_describe}
Danh mục sản phẩm: {category}
Từ khóa tìm kiếm: {keywords}
Số lượng từ khóa: {number_keywords}
Mô tả in thường: {des_lower}
Mô tả in hoa: {des_upper}
""")

        case 2:
            if "shop" not in locals():
                print("Bạn chưa nhập thông tin shop")
                continue

            shop_after = shop.strip().lower().replace(" ", "-")

            print(f"""
Tên shop ban đầu: {shop}

Tên shop sau khi chuẩn hóa: shop-{shop_after}
""")

        case 3:

            discount_code = input(
                "Nhập mã giảm giá cần kiểm tra: "
            ).strip()

            if discount_code == "":
                print("Mã giảm giá không được rỗng")

            elif " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")

            elif len(discount_code) < 6 or len(discount_code) > 12:
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

            elif discount_code != discount_code.upper():
                print("Mã giảm giá phải được viết hoa toàn bộ")

            elif not discount_code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

            elif not discount_code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")

            else:
                print("Mã giảm giá hợp lệ")

        case 4:
            if describe == "":
                print("Bạn chưa nhập mô tả sản phẩm")
                continue

            find_keyword = input(
                "Nhập từ khóa cần tìm: "
            ).strip()

            replace_keyword = input(
                "Nhập từ khóa thay thế: "
            ).strip()

            if find_keyword in describe:
                count_keyword = describe.count(find_keyword)
                new_describe = describe.replace(find_keyword, replace_keyword)

                print(f"""
Số lần xuất hiện của từ khóa: {count_keyword}
Mô tả sau khi thay thế:
{new_describe}
""")

            else:
                print("Không tìm thấy từ khóa trong mô tả sản phẩm")

        case 5:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại")