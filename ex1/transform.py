from abc import ABC, abstractmethod
from ex0.creatures import Creature
from ex0.factories import CreatureFactory


class TransformCapability(ABC):
    def __init__(self) -> None:
        self.is_transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        pass

    @abstractmethod
    def revert(self) -> str:
        pass


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Shiftling", "Normal")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if self.is_transformed:
            out = (f"{self.name} performs a boosted strike!")
        else:
            out = (f"{self.name} attacks normally.")
        return out

    def transform(self) -> str:
        self.is_transformed = True
        return (f"{self.name} shifts into a sharper form!")

    def revert(self) -> str:
        self.is_transformed = False
        return (f"{self.name} returns to normal.")


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Morphagon", "Normal/Dragon")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if self.is_transformed:
            out = (f"{self.name} unleashes a devastating morph strike!")
        else:
            out = (f"{self.name} attacks normally.")
        return out

    def transform(self) -> str:
        self.is_transformed = True
        return (f"{self.name} morphs into a dragonic battle form!")

    def revert(self) -> str:
        self.is_transformed = False
        return (f"{self.name} stabilizes its form.")


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Shiftling:
        return Shiftling()

    def create_evolved(self) -> Morphagon:
        return Morphagon()
