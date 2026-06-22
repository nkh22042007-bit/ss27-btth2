from product_package.model import BaseProduct, ColdStorageProduct, HazardousProduct, HybridPremiumProduct
from utils import controller as ctrl


def main():
    # Khởi tạo 2 biến trạng thái quản lý kho theo yêu cầu
    products = [ColdStorageProduct("AMZ1234567", "KẸO LỚN", -10),
                HybridPremiumProduct("AMZ1234568", "KẸO NHỎ", -10),]
    current_product = ColdStorageProduct("AMZ1234567", "KẸO LỚN", -10)

    while True:
        print("\n===== AMAZON INVENTORY SIMULATOR PRO =====")
        print("1. Đăng ký mã hàng hóa mới (Chọn loại sản phẩm)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Giao dịch Nhập / Xuất kho (Đa hình)")
        print("4. Kiểm tra điều kiện bảo quản / Tính chi phí phụ trội")
        print("5. Kiểm tra tính năng gộp lô hàng & So sánh tồn kho (Overloading)")
        print("6. Điều phối vận chuyển qua Đối tác thứ ba (Duck Typing)")
        print("7. Thoát chương trình")
        print("==========================================")

        choice_str = input("Chọn chức năng (1-7): ").strip()

        # Bẫy kiểm duyệt dữ liệu nhập vào
        if not choice_str:
            print("[Lỗi]: Vui lòng chọn một số chức năng từ 1 đến 7!")
            continue

        try:
            user_choice = int(choice_str)
        except ValueError:
            print("[Lỗi]: Định dạng sai! Vui lòng chỉ nhập số nguyên.")
            continue

        # Điều hướng luồng Menu bằng match-case
        match user_choice:
            case 1:
                # Tính năng 1: Đăng ký mã hàng hóa mới
                current_product = ctrl.add_new_product(products)

            case 2:
                # Tính năng 2: Xem thông tin & MRO
                ctrl.display_info(current_product)

            case 3:
                # Tính năng 3: Giao dịch Nhập/Xuất kho
                ctrl.import_or_export(current_product)

            case 4:
                # Tính năng 4: Điều kiện bảo quản
                ctrl.calcute_cold_fee(current_product)

            case 5:
                # Tính năng 5: Gộp lô hàng & So sánh
                ctrl.compare_products(products, current_product)
            case 6:
                # Tính năng 6: Đối tác vận chuyển thứ ba
                ctrl.handle_duck_typing(current_product)
            case 7:
                print("\nCảm ơn đã trải nghiệm hệ thống Amazon Inventory Pro!")
                break
            case _:
                print(
                    "[Lỗi]: Lựa chọn nằm ngoài phạm vi! Vui lòng nhập số từ 1 đến 7.")


if __name__ == "__main__":
    main()
