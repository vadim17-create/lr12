class Client:
    def __init__(self, name: str, cargo_weight: float, is_vip: bool = False):
        self.name = name
        self.cargo_weight = cargo_weight
        self.is_vip = is_vip
    
    def __str__(self):
        vip = "VIP" if self.is_vip else "обычный"
        return f"Клиент: {self.name}, Груз: {self.cargo_weight}т, Статус: {vip}"