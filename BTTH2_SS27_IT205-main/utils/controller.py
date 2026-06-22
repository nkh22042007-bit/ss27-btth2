# module quản lý xử lí nghiệp vụ cho chương trình
from product_package.model import BaseProduct, ColdStorageProduct, HazardousProduct, HybridPremiumProduct, FedEx, DHLCarrier

products = []
# *** Chức năng 1: Đăng ký mã hàng hóa mới


def add_new_product(products: list):

    print("--- CHỌN LOẠI SẢN PHẨM KHỞI TẠO ---")
    while True:
        try:
            subchoice = int(input("""1. Cold Storage Product (Hàng Đông Lạnh)
2. Hazardous Product (Hàng Nguy Hiểm)
3. Hybrid Premium Product (Hàng Lai Cao Cấp)
chọn loại sản phẩm (1-3): """))
            break
        except ValueError:
            print("Vui lòng chọn từ 1 đến 3")

    # nhập vào thông tin rồi đưa vào từng thằng riêng

    # mã sp

    while True:
        raw_code = input(
            "Nhập vào mã sản phẩm (Ví dụ: AMZ1234567): ").strip().upper()
        try:
            product_code = BaseProduct.validate_product_code(raw_code)
            break

        except (TypeError, ValueError) as e:
            print(f"Thất bại: {e}")

    # tên sản phẩm
    while True:
        raw_name = input("NHập vào tên sản phẩm: ").strip()
        try:
            product_name = BaseProduct.validate_name(raw_name)
            break
        except (ValueError, TypeError) as e:
            print(f"Thất bại: {e}")

    # nhiệt độ
    while True:
        raw_temp = float(input("Nhập nhiệt độ bảo quản yêu cầu (độ C): "))
        try:
            required_temperature = BaseProduct.valid_number(raw_temp)
            break
        except (ValueError, TypeError) as e:
            print(f"Thất bại: {e}")

    match subchoice:
        case 1:
            new_account = ColdStorageProduct(
                product_code, product_name, required_temperature)
        case 2:
            new_account = HazardousProduct(
                product_code, product_name, required_temperature)
        case 3:
            new_account = HybridPremiumProduct(
                product_code, product_name, required_temperature)

    products.append(new_account)
    print(f"Đã thêm thành công tài khoản: {product_name.upper()}")
    return new_account

# *** Chức năng 2: Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)


def display_info(current_product):

    if current_product is None:
        print("Vui lòng chọn tính năng 1 trước!")
        return

    print("--- THÔNG TIN SẢN PHẨM HIỆN TẠI ---")
    print(f"Tên sản phẩm: {current_product.__class__.__name__}")
    print(f"Chuỗi kho:: {current_product.warehouse_name}")
    print(f"Mã sản phẩm: {current_product.product_code}")
    print(f"Tên sản phẩm: {current_product.product_name.upper()}")
    print(f"Số lượng tồn kho: {current_product.stock_quantity} đơn vị")
    print(f"Nhiệt độ yêu cầu: : {current_product.required_temperature} độ c")

    if hasattr(current_product, "max_safety_limit"):
        print(
            f"Hạn mức an toàn tối đa: {current_product.max_safety_limit} đơn vị")


# *** Chức năng 3: Giao dịch Nhập / Xuất kho (Đa hình)
def import_or_export(current_product):
    if current_product is None:
        print("Vui lòng chọn tính năng 1 trước!")
        return

    print("1. Nhập kho")
    print("2. Xuất kho")
    sub_choice = int(input("Chọn giao dịch (1-2): "))

    if sub_choice not in [1, 2]:
        print("❌ Lỗi: Lựa chọn giao dịch không hợp lệ!")
        return

    # nhập số lượng cần xuất
    raw_quantity = int(input("Nhập số lượng cần giao dịch: "))

    try:

        quantity = BaseProduct.valid_number(raw_quantity)

        # Chặn số âm để bảo vệ kho
        if quantity <= 0:
            print("❌ Số lượng phải lớn hơn 0!")
            return

    except (ValueError, TypeError) as e:
        print(f"Thất bại: {e}")
        return

    # tính đa hình polymorphism
    match sub_choice:
        case 1:
            print("--- Tiến hành nhập kho ---")
            current_product.import_stock(quantity)
        case 2:
            print("\n--- TIẾN HÀNH XUẤT KHO ---")
            current_product.export_stock(quantity)


# *** Chức năng 4: Kiểm tra điều kiện bảo quản / Tính chi phí phụ trội
def calcute_cold_fee(current_product):

    if current_product is None:
        print("Vui lòng chọn tính năng 1 trước!")
        return

    print("--- TÍNH PHÍ BẢO QUẢN ĐÔNG LẠNH ---")
    if hasattr(current_product, "apply_cooling_cost") and callable(current_product.apply_cooling_cost):
        current_product.apply_cooling_cost()
    else:
        print(f"❌ Tính năng không hỗ trợ: Sản phẩm thuộc nhóm {current_product.__class__.__name__}, "
              f"không có tính chất đông lạnh để tính chi phí phụ trội.")


# *** Chức năng 5: Kiểm tra tính năng gộp lô hàng & So sánh tồn kho (Overloading)
def compare_products(products: list, current_product):

    if len(products) < 2:
        print("phải có 2 sản phẩm trong giỏ hàng!")
        return

    print(
        f"Sản phẩm hiện tại (A): {current_product.product_name.upper()} (Tồn kho: {current_product.stock_quantity} đơn vị)")
    print(
        f"Chọn sản phẩm đối ứng (B) từ danh sách: {products[1].product_code} ({products[1].product_name.upper()} - Tồn kho: {products[1].stock_quantity} đơn vị)")

    if products[0] < products[1]:
        print(
            "[Kết quả So sánh (__lt__)]: Tồn kho sản phẩm A ÍT HƠN tồn kho sản phẩm B.")
    else:
        print(
            "[Kết quả So sánh (__lt__)]: Tồn kho sản phẩm A NHIỀU HƠN tồn kho sản phẩm B.")

    total_revenue = current_product + products[1]
    print(
        f"[Kết quả Tổng hợp (__add__)]: Tổng số lượng tồn kho của cả 2 mã sản phẩm là: {total_revenue} đơn vị.")


# *** Chức năng 6: Điều phối vận chuyển qua Đối tác thứ ba (Duck Typing)


def dispatch_to_carrier(carrier_agent, current_product, quantity: int):
    """Hàm độc lập hoàn toàn, không quan tâm carrier_agent thuộc lớp nào,
    miễn là đối tượng truyền vào có phương thức 'ship_package'.
    """

    if current_product is None:
        print(
            "❌ Thất bại: Hệ thống chưa có sản phẩm active. Vui lòng mở Chức năng 1 trước!")
        return

    print("\n--- THANH TOÁN & ĐIỀU PHỐI VẬN CHUYỂN QỦA ĐỐI TÁC THỨ BA ---")
    print("1. Vận chuyển qua FedEx (Đường bộ)")
    print("2. Vận chuyển qua DHL Express (Đường hàng không)")
    carrier_choice = input("Chọn đối tác vận chuyển (1-2): ").strip()

    if carrier_choice not in ["1", "2"]:
        print("❌ Lỗi: Lựa chọn đối tác không hợp lệ!")
        return

    # Nhận số lượng và bẫy lỗi gõ chữ bậy bạ làm sập App
    try:
        raw_quantity = int(input("Nhập số lượng hàng hóa cần vận chuyển: "))
        quantity = BaseProduct.valid_number(raw_quantity)

        if quantity <= 0:
            print("❌ Thất bại: Số lượng hàng đi giao phải lớn hơn 0!")
            return
    except ValueError:
        print("❌ Thất bại: Số lượng bắt buộc phải là số nguyên!")
        return
    except TypeError as e:
        print(f"❌ Thất bại: {e}")
        return


def dispatch_to_carrier(carrier_agent, product, quantity: int):

    carrier_agent.ship_package(product, quantity)


# =========================================================================
# GIAO DIỆN CHỨC NĂNG VÀ BẪY LỖI ÉP KIỂU SỐ TẠI CONTROLLER
# =========================================================================
def handle_duck_typing(current_product):
    """Chức năng 6: Điều phối vận chuyển qua Đối tác thứ ba (Duck Typing)."""
    if current_product is None:
        print(
            "❌ Thất bại: Hệ thống chưa có sản phẩm active. Vui lòng mở Chức năng 1 trước!")
        return

    print("\n--- THANH TOÁN & ĐIỀU PHỐI VẬN CHUYỂN QỦA ĐỐI TÁC THỨ BA ---")
    print("1. Vận chuyển qua FedEx (Đường bộ)")
    print("2. Vận chuyển qua DHL Express (Đường hàng không)")
    carrier_choice = input("Chọn đối tác vận chuyển (1-2): ").strip()

    if carrier_choice not in ["1", "2"]:
        print("❌ Lỗi: Lựa chọn đối tác không hợp lệ!")
        return

    # Nhận số lượng và bẫy lỗi gõ chữ bậy bạ làm sập App
    try:
        raw_quantity = int(input("Nhập số lượng hàng hóa cần vận chuyển: "))
        quantity = BaseProduct.valid_number(raw_quantity)

        if quantity <= 0:
            print("❌ Thất bại: Số lượng hàng đi giao phải lớn hơn 0!")
            return
    except ValueError:
        print("❌ Thất bại: Số lượng bắt buộc phải là số nguyên!")
        return
    except TypeError as e:
        print(f"❌ Thất bại: {e}")
        return

    # Khởi tạo Object đối tác động (Chơi hệ Duck Typing)
    # gateway nhận diện class độc lập tương ứng
    carrier_agent = FedEx() if carrier_choice == "1" else DHLCarrier()

    # Kích hoạt luồng chạy xuyên không qua hàm toàn cục độc lập
    dispatch_to_carrier(carrier_agent, current_product, quantity)
