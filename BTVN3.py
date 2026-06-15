import re
class MemberCard:
    point_value_vnd = 1000
    def __init__(self,card_id,name):
        self.card_id = card_id
        self.name = name
        self.__point = 0
        self.__tier = "Standard"
    
    @property
    def point(self):
        return self.__point
    
    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.fullmatch(r"RC\d{2}", card_id))
    
    @classmethod
    def update_point(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    def earn_point(self, bill_amount):
        new_point = bill_amount // 10000
        old_tier = self.__tier
        self.__point += new_point
        if self.__point >= 100:
            self.__tier = "VIP"
        update = old_tier != self.__tier
        return new_point, update
    def redeem_points(self, points_to_use):
        if points_to_use < 0:
            return False,0
        if points_to_use > self.__point:
            return False,0
        self.__point -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd
        return True,discount
    
member_cards = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]
def find_card(card_id):
    for card in member_cards:
        if card.card_id == card_id:
            return card
    return None

def case_1():
    if not member_cards:
        print("Chưa có thẻ thành viên nào")
        return
    for i, card in enumerate(member_cards):
        print(f"{i}. Mã: {card.card_id} | Tên: {card.name} | Điểm: {card.point} | Hạng: {card.tier}")

def case_2():
    print("Đăng ký thành viên:")
    card_id = input("Nhập mã thẻ: ").strip()
    if find_card(card_id):
        print("Mã thẻ đã tồn tại trong hẹ thống")
        return
    
    if not MemberCard.is_valid_card_id(card_id):
        print("Mã thẻ không hợp lệ")
        return
    
    name = input("Nhập tên khách hàng: ").strip()
    new_card = MemberCard(card_id, name)
    member_cards.append(new_card)
    print("Đăng ký thành công")

def case_3():
    print("Tích điểm")
    card_id = input("Nhập mã thẻ: ").strip()
    card = find_card(card_id)

    if not card:
        print("Không tìm thấy thành viên")
        return
    try:
        bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
        if bill_amount <= 0:
            print("Hóa đơn phải hơn 0")
            return
    except ValueError:
        print("Dữ liệu không hợp lệ")
        return
    new_point,update = card.earn_point(bill_amount)
    print(f"Khách hàng: {card.name}")
    print(f"Hóa đơn: {bill_amount}VNĐ")
    print(f"Số điểm được tích: {new_point}")
    print(f"Tổng điểm hiện tại: {card.point}")

    if update:
        print("Khách hàng được nâng hạng")
    print(f"Hạng thẻ hiện tại: {card.tier}")

def case_4():
    print("Tiêu điểm")
    card_id = input("Nhập mã thẻ: ").strip()
    card = find_card(card_id)
    if not card:
        print("Không tìm thấy thành viên")
        return
    try:
        point_to_use = int(input("Nhập số điểm cần dùng: "))
        if point_to_use < 0:
            print("Số điểm phải hớn 0")
            return
    except ValueError:
        print("Dữ liệu không hợp lệ")
        return
    success,discount = card.redeem_points(point_to_use)

    if success:
        print(f"Đã trừ {point_to_use} điểm")
        print(f"Khách hàng đã được giảm giá {discount} VNĐ vào hóa đơn ")
        print(f"Số điểm còn lại: {card.point}")
        print(f"Hạng thẻ hiện tại: {card.tier}")
    else:
        print("Không thể đôi điểm")
        print(f"Điểm hiện tại của khách: {card.point}")

def case_5():
    try:
        new_value = int(input("Nhập tỷ giá mới: "))
        if MemberCard.update_point(new_value):
            print(f"Cập nhật tỷ giá thành công {MemberCard.point_value_vnd}")
        else :
            print("Tỷ giá phải lớn hơn 0")
    except ValueError:
        print("Dữ liệu không hợp lệ")

while True:
    print(f"""\nHỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE
1. Xem danh sách thẻ thành viên
2. Đăng ký thẻ mới
3. Khách mua hàng (Tích điểm)
4. Khách dùng điểm (Đổi ưu đãi)
5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)
6. Thoát chương trình""")
    chooce = int(input("Nhập chức năng(1-6): "))
    match chooce:
        case 1:
            case_1()
        case 2:
            case_2()
        case 3:
            case_3()
        case 4:
            case_4()
        case 5:
            case_5()