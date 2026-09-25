#!/usr/bin/env python3

import ex1


def test_healing(factory: ex1.HealingCreatureFactory) -> None:
    base = factory.create_base()
    print(" base:")
    print(f"{base.describe()}")
    print(f"{base.attack()}")
    print(f"{base.heal()}")
    evolved = factory.create_evolved()
    print(" evolved:")
    print(f"{evolved.describe()}")
    print(f"{evolved.attack()}")
    print(f"{evolved.heal()}")


def test_transf(factory: ex1.TransformCreatureFactory) -> None:
    base = factory.create_base()
    print(" base:")
    print(f"{base.describe()}")
    print(f"{base.attack()}")
    print(f"{base.transform()}")
    print(f"{base.attack()}")
    print(f"{base.revert()}")
    evolved = factory.create_evolved()
    print(" evolved:")
    print(f"{evolved.describe()}")
    print(f"{evolved.attack()}")
    print(f"{evolved.transform()}")
    print(f"{evolved.attack()}")
    print(f"{evolved.revert()}")


def main() -> None:
    print("Testing Creature with healing capability")
    healing_factory = ex1.HealingCreatureFactory()
    test_healing(healing_factory)
    print()
    print("Testing Creature with transform capability")
    transf_factory = ex1.TransformCreatureFactory()
    test_transf(transf_factory)


if __name__ == "__main__":
    main()
