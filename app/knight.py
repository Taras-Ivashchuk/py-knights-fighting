from __future__ import annotations


class Knight:
    """Represents the real knight"""

    def __init__(
            self,
            name: str,
            power: int,
            hp: int,
            armour: list[dict],
            weapon: dict,
            potion: dict
    ) -> None:
        self.name = name
        self.power = power
        self.hp = hp
        self.armour = armour
        self.weapon = weapon
        self.potion = potion
        self.protection = 0

    def apply_armour(self) -> None:
        for item in self.armour:
            self.protection += item["protection"]

        print(f"{self.name} applied his: ")
        for armour in self.armour:
            print(f"\t{armour["part"]}")

    def apply_weapon(self, other: Knight) -> None:
        self.power += self.weapon["power"]
        print(f"{self.name} hits {other.name} with {self.weapon["name"]}")

    def apply_potion(self) -> None:
        if self.potion is not None:
            if "power" in self.potion["effect"]:
                self.power += self.potion["effect"]["power"]

            if "protection" in self.potion["effect"]:
                self.protection += self.potion["effect"]["protection"]

            if "hp" in self.potion["effect"]:
                self.hp += self.potion["effect"]["hp"]

        if self.potion:
            print(f"{self.name} drank potion {self.potion["name"]}")

    def __repr__(self) -> str:
        return f"""
        Name: {self.name}
        Power: {self.power}
        Health: {self.hp}
        Armour: {self.armour}
        Weapon: {self.weapon}
        Potion: {self.potion}
        Protection: {self.protection}
        """
