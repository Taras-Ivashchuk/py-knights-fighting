from app.battle import Battle


def battle(config: dict) -> dict:
    battle = Battle(config)
    res = battle.go()
    return res
