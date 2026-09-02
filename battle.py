#!/usr/bin/env python3

import ex0


def test_factory(factory: ex0.CreatureFactory) -> None:
    print("Testing factory")
    base = factory.create_base()
    print(f"{base.describe()}")
    print(f"{base.attack()}")
    evolved = factory.create_evolved()
    print(f"{evolved.describe()}")
    print(f"{evolved.attack()}")


def test_battle(fire: ex0.CreatureFactory, aqua: ex0.CreatureFactory) -> None:
    print("Testing battle")
    fire_base = fire.create_base()
    aqua_base = aqua.create_base()
    print(f"{fire_base.describe()}")
    print(" vs.")
    print(f"{aqua_base.describe()}")
    print(f"{fire_base.attack()}")
    print(f"{aqua_base.attack()}")


def main() -> None:
    flame_factory = ex0.FlameFactory()
    aqua_factory = ex0.AquaFactory()
    test_factory(flame_factory)
    print()
    test_factory(aqua_factory)
    print()
    test_battle(flame_factory, aqua_factory)


if __name__ == "__main__":
    main()
