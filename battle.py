#!/usr/bin/env python3

import ex0


def test_factory(factory: ex0.CreatureFactory) -> None:
    print("Testing factory")
    base = factory.create_base()
    print(base.describe())
    print(base.attack())
    evolved = factory.create_evolved()
    print(evolved.describe())
    print(evolved.attack())


def test_battle(fire: ex0.CreatureFactory, aqua: ex0.CreatureFactory) -> None:
    print("Testing battle")
    fire_base = fire.create_base()
    aqua_base = aqua.create_base()
    print(fire_base.describe())
    print(" vs.")
    print(aqua_base.describe())
    print(" fight!")
    print(fire_base.attack())
    print(aqua_base.attack())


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
