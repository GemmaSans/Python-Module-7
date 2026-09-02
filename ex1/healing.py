from abc import ABC, abstractmethod
from ex0.creatures import Creature
from ex0.factories import CreatureFactory


class HealCapability(ABC):
    @abstractmethod
    def heal(self, target: str = "itself") -> str:
        pass


class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Sproutling", "Grass")

    def attack(self) -> str:
        out = (f"{self.name} uses Vine Whip!")
        return out

    def heal(self, target: str = "itself") -> str:
        return (f"{self.name} heals {target} for a small amount")


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        out = (f"{self.name} uses Petal Dance!")
        return out

    def heal(self, target: str = "itself and others") -> str:
        return (f"{self.name} heals {target} for a large amount")


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Sproutling:
        return Sproutling()

    def create_evolved(self) -> Bloomelle:
        return Bloomelle()
