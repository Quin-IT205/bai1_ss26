class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor
    
    def __gt__(self, other):
        Warrior.get_total_power(self)
        return Warrior(self.name, self.hp, self.attack_power, self.bonus_armor)

w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 200
w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 190

print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")


# Giải thích chi tiết tại sao dòng print(f"Chiến binh {w1.name}...") lại văng lỗi AttributeError? :
# => nếu KHÔNG gọi super().__init__(...)
# -> self.name, self.hp, self.attack_power KHÔNG được khởi tạo
# -> Khi gọi w1.name sẽ bị AttributeError

# Lập trình viên đã thiếu cú pháp: super().__init__(name, hp, attack_power)


# Nếu không dùng super().__init__(...), làm cách nào khác (dù không được khuyến khích) : Character.__init__(self, name, hp, attack_power)


# Giả sử Lỗi 1 đã được sửa. Khi chương trình chạy đến dòng if w1 > w2:, console sẽ in ra lỗi (Exception) tên là TypeError

# Vì sao toán tử > không hoạt động?
# Vì Python không biết so sánh 2 object tự định nghĩa
# -> cần override dunder method __gt__()