from abc import ABC, abstractmethod

class Champion(ABC):
    """Lớp cơ sở trừu tượng quy định cấu trúc bắt buộc cho mọi quân cờ."""
    
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp
        self.base_atk = base_atk

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        """Phương thức trừu tượng tính sát thương kỹ năng (Tính đa hình)."""
        pass

    def get_combat_power(self) -> float:
        """Tính điểm chiến lực tổng hợp của quân cờ theo công thức chuẩn."""
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        """Nạp chồng toán tử '+' để tính tổng chiến lực đội hình hoặc cộng dồn."""
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        """Hỗ trợ toán tử cộng đảo ngược (phục vụ hàm sum() toán tử với giá trị khởi tạo)."""
        return self.__add__(other)

    def __gt__(self, other):
        """Nạp chồng toán tử '>' để so sánh chiến lực trực tiếp giữa 2 quân cờ."""
        if not isinstance(other, Champion):
            return NotImplemented
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    """Hệ Chiến Binh: Sát thương kỹ năng phụ thuộc vào sức mạnh công kích và giáp bổ sung."""
    
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, bonus_armor: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.bonus_armor = bonus_armor

    def calculate_skill_damage(self) -> float:
        return (self.base_atk * 1.2) + self.bonus_armor


class Mage(Champion):
    """Hệ Pháp Sư: Sát thương kỹ năng bùng nổ dựa vào chỉ số sức mạnh phép thuật."""
    
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, spell_power: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.spell_power = spell_power

    def calculate_skill_damage(self) -> float:
        return self.base_atk + (self.spell_power * 2.5)


if __name__ == "__main__":
    print("=== KHỞI TẠO FRAMEWORK QUẢN LÝ ĐỘI HÌNH BÀI BẢN ===")
    
    try:
        faulty_piece = Champion("ERR01", "Tướng Lỗi", 100, 10)
    except TypeError:
        print("[Hệ thống]: Bảo vệ thành công! Không thể khởi tạo trực tiếp lớp Champion trừu tượng.\n")

    garen = Warrior("WAR01", "Garen", base_hp=800, base_atk=70, bonus_armor=50)
    lux = Mage("MAG01", "Lux", base_hp=500, base_atk=45, spell_power=120)

    print(f" Quân cờ {garen.name} (Chiến binh) - Sát thương kỹ năng: {garen.calculate_skill_damage()} | Chiến lực: {garen.get_combat_power()}")
    print(f" Quân cờ {lux.name} (Pháp sư) - Sát thương kỹ năng: {lux.calculate_skill_damage()} | Chiến lực: {lux.get_combat_power()}")
    print("-" * 65)

    print("=== GIẢ LẬP ĐẤU ĐƠN 1v1 ===")
    if garen > lux:
        print(f"⚔️ {garen.name} đánh bại {lux.name} dựa trên điểm chiến lực tổng hợp!")
    else:
        print(f"🔮 {lux.name} hủy diệt {garen.name} bằng lượng sát thương phép vượt trội!")
    print("-" * 65)

    print("=== TÍNH TOÁN ĐỘI HÌNH AUTO-BATTLER ===")
    my_squad = [garen, lux]
    
    total_squad_power = sum(my_squad)
    
    print(f"Danh sách quân cờ ra trận: {[champion.name for champion in my_squad]}")
    print(f" Tổng sức mạnh chiến đấu của toàn đội hình: {total_squad_power} điểm.")