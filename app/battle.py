from app.knight import Knight


class Battle:
    def __init__(self, base_knights_config: dict) -> None:
        self.base_knights_config = base_knights_config
        self.knights = {
            k: Knight(**v)
            for k, v
            in self.base_knights_config.items()
        }
        self.pairs = self.generate_pairs()

    def generate_pairs(self) -> list[Knight]:
        ordered_names = [
            list(self.base_knights_config)[inx]
            for i in range(2)
            for inx, knight in enumerate(list(self.base_knights_config))
            if inx % 2 == i
        ]
        pairs = []
        for i in range(0, len(ordered_names) // 2 + 1, 2):
            knight1 = self.knights[ordered_names[i]]
            knight2 = self.knights[ordered_names[i + 1]]
            pairs.append(([knight1, knight2]))

        return pairs

    def prepare_to_fight(self) -> None:
        for k1, k2 in self.pairs:
            k1.apply_armour()
            k1.apply_weapon(k2)
            k1.apply_potion()

            k2.apply_armour()
            k2.apply_weapon(k1)
            k2.apply_potion()

    def fight(self) -> dict:
        print("*" * 20)
        print("FIGHT STARTED!!!!!")
        print("*" * 20)
        for k1, k2 in self.pairs:
            # while k1.hp > 0 and k2.hp > 0:
            damage = max(0, k1.power - k2.protection)
            k2.hp -= damage

            if k2.hp <= 0:
                k2.hp = 0

            damage = max(0, k2.power - k1.protection)
            k1.hp -= damage

            if k1.hp <= 0:
                k1.hp = 0

        print("*" * 20)
        print("FIGHT FINISHED!!!!!")
        print("*" * 20)

        return {k.name: k.hp for k in self.knights.values()}

    def go(self) -> dict:
        self.prepare_to_fight()
        return self.fight()
