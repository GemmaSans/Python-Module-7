from abc import ABC, abstractmethod
from typing import cast
from ex0.creatures import Creature
from ex1.healing import HealCapability
from ex1.transform import TransformCapability


class StrategyError(Exception):
    def __init__(self, output: str = "Invalid strategy") -> None:
        super().__init__(output)


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> str:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        return creature.attack()

    def is_valid(self, creature: Creature) -> bool:
        return True


class AggressiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        if self.is_valid(creature):
            cast_creat = cast(TransformCapability, creature)
            out = (cast_creat.transform() + "\n" +
                   creature.attack() + "\n" + cast_creat.revert())
            return out
        else:
            raise StrategyError(f"Invalid Creature '{creature.name}' for "
                                "this aggressive strategy")

    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, TransformCapability):
            return True
        return False


class DefensiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        if self.is_valid(creature):
            cast_creat = cast(HealCapability, creature)
            out = (creature.attack() + "\n" + cast_creat.heal())
            return out
        else:
            raise StrategyError(f"Invalid Creature '{creature.name}' for "
                                "this defensive strategy")

    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, HealCapability):
            return True
        return False
