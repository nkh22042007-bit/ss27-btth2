# module tạo các model lớp cha và lớp con
from abc import ABC, abstractmethod


# lớp cha baseProduct

class BaseProduct(ABC):

    # class attribute
    warehouse_name = "Amazon Logistics"
    base_storage_fee = 5000  # phí cơ bản/ ngày

    # istance attribute
    def __init__(self, product_code: str, product_name: str, required_temperature: float):
        self.product_code = self.validate_product_code(product_code)
        self.product_name = self.validate_name(product_name)
        self.required_temperature = self.valid_number(required_temperature)
        self.__stock_quantity = 0

    # getter property

    @property
    def stock_quantity(self) -> int:
        return self.__stock_quantity

    # # abstract method
    @abstractmethod
    def import_stock(self, quantity: int):
        pass

    @abstractmethod
    def export_stock(self, quantity: int):
        pass

    # tăng và giảm stock_quantity

    def _increase_quantity(self, quantity: int):
        self.__stock_quantity += quantity

    def _decrease_quantity(self, quantity: int):
        self.__stock_quantity -= quantity

    # Operator Overloading

    def __add__(self, other) -> int:
        return self.__stock_quantity + other.__stock_quantity

    def __lt__(self, other) -> bool:
        return self.__stock_quantity < other.__stock_quantity

    # static method validate
    @staticmethod
    def validate_product_code(product_code: str) -> str:

        # xóa khoảng trắng trước
        format_product_code = product_code.replace(" ", "")

        if not isinstance(format_product_code, str):
            raise TypeError("Kiểu dữ liệu phải là chuỗi!")

        if not format_product_code[:3].startswith("AMZ"):
            raise ValueError("3 chữ đầu phải là AMZ!")

        if not format_product_code[3:].isdigit():
            raise ValueError("7 chữ sau cùng phải là số!")

        if len(format_product_code) != 10:
            raise ValueError("Mã sản phẩm phải có đúng 10 ký tự")

        return format_product_code

    # format chuỗi lại cho đúng định dạng
    @staticmethod
    def format_string(string: str) -> str:
        cleaned_string = string.replace("  ", " ")

        return cleaned_string

    # valid chuỗi
    @staticmethod
    def validate_name(product_name: str) -> str:

        # lọc khoảng trắng trước
        format_name = BaseProduct.format_string(product_name)

        if not isinstance(format_name, str):
            raise TypeError("Tên phải là kiểu chuỗi")

        # cắt khoảng trắng hòa toàn vì space cũng là 1 kí tự đặc biệt
        check_special_word = product_name.replace(" ", "")

        if not check_special_word.isalpha():
            raise ValueError("Tên không được chứ số và kí tự đặc biệt")

        return format_name.title()
    # valid số

    @staticmethod
    def valid_number(required_temperature: float) -> float | int:

        if not isinstance(required_temperature, (float, int)):
            raise TypeError("Dữ liệu phải là số!")
        return required_temperature

    # class methodd
    @classmethod
    def update_warehouse_name(cls, new_name: str):
        old_name = cls.warehouse_name
        # validate
        clean_name = BaseProduct.validate_name(new_name)

        cls.warehouse_name = clean_name
        print(f"Cập nhật thành công tên từ {old_name} thành {clean_name}")


# lớp con 1
class ColdStorageProduct(BaseProduct):

    def __init__(self, product_code, product_name, required_temperature):
        super().__init__(product_code, product_name, required_temperature)

    # method overRide

    def import_stock(self, quantity):

        # check quantity trc khi nhapp
        check_quantity = self.valid_number(quantity)

        self._increase_quantity(check_quantity)
        print(f"Đã nhập thành công: {quantity} đơn hàng!")

    # hàng đông lạnh xuất đi hao hụt 5%
    def export_stock(self, quantity):

        # ngăn chặn xuất kho khi stock = 0

        if self.stock_quantity <= 0:
            print("Hệ thống hiện tại chưa có đơn hàng để xuất!")
            return

        check_quantity = self.valid_number(quantity)

        total_decrease = check_quantity + (check_quantity * 0.05)

        print(
            f"Số lượng hao hụt bảo quản (5%): {check_quantity * 0.05} đơn vị")
        print(
            f"Đã xuất thành công {total_decrease} đơn hàng (đã tính hao hụt)")

        # giảm hàng trong kho thực tế
        self._decrease_quantity(total_decrease)

    # instance method
    def apply_cooling_cost(self) -> float:
        # Chặn bẫy lỗi: Nếu kho trống không có hàng thì chi phí bằng 0
        if self.stock_quantity <= 0:
            print(
                "❄️ [Hệ thống]: Kho hiện tại trống, chi phí làm lạnh phát sinh: 0 VND.")
            return 0.0

        # nhiệt độ càng âm sâu thì chi phí phụ trội càng cao
        cooling_multiplier = 1 + (abs(self.required_temperature) / 10)

        total_cost = self.stock_quantity * self.base_storage_fee * cooling_multiplier

        print(
            f"❄️ [Hệ thống làm lạnh]: Duy trì nhiệt độ mục tiêu: {self.required_temperature}°C")
        print(f"💰 Tồn kho hiện tại: {self.stock_quantity} sản phẩm.")
        print(
            f"💸 Tổng chi phí bảo quản đông lạnh phát sinh/ngày: {total_cost:,} VND.")

        return float(total_cost)


# =========================================================================
# 2.3. SUBCLASS 2: HazardousProduct (HÀNG HÓA NGUY HIỂM / HẠN MỨC LƯU TRỮ)
# =========================================================================
class HazardousProduct(BaseProduct):
    """Lớp quản lý các mặt hàng hóa chất, chất dễ cháy có hạn mức an toàn nghiêm ngặt."""

    def __init__(self, product_code: str, product_name: str, required_temperature: float, max_safety_limit: int = 500):
        # Kế thừa trọn vẹn 3 tham số bắt buộc từ lớp cha BaseProduct thông qua super()
        super().__init__(product_code, product_name, required_temperature)

        # Đúc thêm thuộc tính giới hạn lưu trữ an toàn đặc thù (mặc định 500 đơn vị nếu không truyền)
        self.max_safety_limit = self.validate_safety_limit(max_safety_limit)

    # -------------------------------------------------------------------------
    # METHOD OVERRIDING (GHI ĐÈ PHƯƠNG THỨC ĐỂ THIẾT LẬP CHỐT CHẶN AN TOÀN)
    # -------------------------------------------------------------------------
    def import_stock(self, quantity: int):
        """Nhập kho có kiểm duyệt chốt chặn an toàn phòng chống cháy nổ."""
        # Xác thực kiểu dữ liệu số lượng nhập
        check_quantity = self.valid_number(quantity)

        if check_quantity <= 0:
            print("❌ Thất bại: Số lượng nhập kho phải lớn hơn 0!")
            return

        # CHỐT CHẶN AN TOÀN: Kiểm tra xem nếu nhập thêm thì có bị tràn bể chứa/vượt ngưỡng không
        if self.stock_quantity + check_quantity > self.max_safety_limit:
            print("⚠️ [CẢNH BÁO AN TOÀN]: Từ chối nhập kho!")
            print(f"   Tồn kho hiện tại ({self.stock_quantity}) + Lô hàng mới ({check_quantity}) "
                  f"= {self.stock_quantity + check_quantity} đơn vị.")
            print(
                f"   Ngưỡng an toàn tối đa cho phép tại phân khu này là: {self.max_safety_limit} đơn vị.")
            return

        # Nếu thỏa mãn điều kiện an toàn, tiến hành tăng lượng tồn kho
        self._increase_quantity(check_quantity)
        print(
            f"📥 [Hazardous]: Nhập kho thành công {check_quantity} đơn vị hàng nguy hiểm.")
        print(
            f"   Hộp chứa hiện tại: {self.stock_quantity}/{self.max_safety_limit} đơn vị.")

    def export_stock(self, quantity: int):
        """Xuất kho bình thường theo quy trình an toàn của Amazon Logistics."""
        if self.stock_quantity <= 0:
            print("❌ Thất bại: Phân khu hóa chất hiện đang trống, không có hàng để xuất!")
            return

        check_quantity = self.valid_number(quantity)

        if check_quantity <= 0:
            print("❌ Thất bại: Số lượng xuất kho phải lớn hơn 0!")
            return

        # Chặn xuất quá số lượng đang có sẵn trong kho
        if check_quantity > self.stock_quantity:
            print(
                f"❌ Thất bại: Không đủ hàng tồn để xuất! Kho chỉ còn {self.stock_quantity} đơn vị.")
            return

        # Tiến hành giảm lượng tồn kho thực tế
        self._decrease_quantity(check_quantity)
        print(
            f"📤 [Hazardous]: Xuất kho thành công {check_quantity} đơn vị hàng hóa chất.")
        print(
            f"   Số lượng còn tồn lại trong phân khu: {self.stock_quantity} đơn vị.")

    # -------------------------------------------------------------------------
    # STATIC METHOD VALIDATE ĐẶC THÙ CHO LỚP CON
    # -------------------------------------------------------------------------
    @staticmethod
    def validate_safety_limit(limit: int) -> int:
        """Kiểm duyệt định dạng ngưỡng lưu trữ an toàn."""
        if not isinstance(limit, int):
            raise TypeError(
                "Hạn mức lưu trữ an toàn phải là kiểu số nguyên (int)!")
        if limit <= 0:
            raise ValueError(
                "Hạn mức lưu trữ an toàn bắt buộc phải lớn hơn 0!")
        return limit


# 2.4. Multiple Inheritance Subclass: HybridPremiumProduct (Đa kế thừa & MRO)
class HybridPremiumProduct(ColdStorageProduct, HazardousProduct):

    def __init__(self, product_code, product_name, required_temperature, max_safety_limit: int = 500):
        super().__init__(product_code, product_name, required_temperature)

        self.max_safety_limit = self.validate_safety_limit(max_safety_limit)

    # chặn ko được vượt quá limit của thằng nguy hiểm

    def import_stock(self, quantity):

        check_quantity = self.valid_number(quantity)

        if self.stock_quantity + check_quantity > self.max_safety_limit:
            print(
                f"⚠️ [Hybrid Cảnh Báo]: Từ chối nhập kho! Lô hàng vượt ngưỡng an toàn {self.max_safety_limit} của phân khu nguy hiểm.")
            return

        super().import_stock(quantity)

    # xuất kho
    def export_stock(self, quantity):
        # tính 5% phí hao hụtt
        super().export_stock(quantity)


# các phương thức vận chuyển vận chuyển
class FedEx:
    """Đối tác vận chuyển FedEx (Lớp độc lập 1)."""
    @staticmethod
    def ship_package(product, quantity: int) -> float:

        if product.stock_quantity > quantity:
            print("Không đủ hàng để vận chuyển")
            return

        print(
            f"[Hệ thống FedEx]: Đang tiếp nhận mã sản phẩm {product.product_code}...")
        print("🚚 Xác thực đối tác bằng Duck Typing thành công!")

        if product.stock_quantity < quantity:
            print(
                f"❌ [FedEx Từ Chối]: Kho Amazon không đủ số lượng hàng tồn ({product.stock_quantity} < {quantity})!")
            return False

        print(
            f"Đơn vị vận chuyển đã tiếp nhận đơn hàng số lượng: {quantity} đơn vị")

        product.export_stock(quantity)
        print(f"Số lượng tồn kho cập nhật: {product.quantity_stock} đơn vị")
        return True


class DHLCarrier:
    """Đối tác vận chuyển FedEx (Lớp độc lập 1)."""
    @staticmethod
    def ship_package(product, quantity: int) -> float:

        if product.stock_quantity > quantity:
            print("Không đủ hàng để vận chuyển")
            return

        print(
            f"[Hệ thống DHLCarrier]: Đang tiếp nhận mã sản phẩm {product.product_code}...")
        print("🚚 Xác thực đối tác bằng Duck Typing thành công!")

        if product.stock_quantity < quantity:
            print(
                f"❌ [DHLCarrier Từ Chối]: Kho Amazon không đủ số lượng hàng tồn ({product.stock_quantity} < {quantity})!")
            return False

        print(
            f"Đơn vị vận chuyển đã tiếp nhận đơn hàng số lượng: {quantity} đơn vị")

        product.export_stock(quantity)
        print(f"Số lượng tồn kho cập nhật: {product.quantity_stock} đơn vị")
        return True
