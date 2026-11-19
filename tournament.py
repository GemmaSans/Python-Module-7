#!/usr/bin/env python3

import ex0
import ex1
import ex2


def battle(opps: list[tuple[ex0.CreatureFactory,
                            ex2.BattleStrategy]]) -> None:
    summary_pairs = []
    creatures = []
    for fact, strat in opps:
        creature = fact.create_base()
        creatures.append((creature, strat))
        s_name = strat.__class__.__name__.replace("Strategy", "")
        summary_pairs.append(f"({creature.name}+{s_name})")

    print(f"[ {', '.join(summary_pairs)} ]")
    print("*** Tournament ***")
    print(f"{len(creatures)} opponents involved")

    for i in range(len(creatures)):
        for j in range(i + 1, len(creatures)):
            opp1, strat1 = creatures[i]
            opp2, strat2 = creatures[j]
            print()
            print("* Battle *")
            print(f"{opp1.describe()}")
            print(" vs.")
            print(f"{opp2.describe()}")
            print(" now fight!")
            try:
                print(strat1.act(opp1))
                print(strat2.act(opp2))
            except ex2.StrategyError as error:
                print(f"Battle error, aborting tournament: {error}")
                return


if __name__ == "__main__":
    try:
        flame_factory = ex0.FlameFactory()
        aqua_factory = ex0.AquaFactory()
        heal_factory = ex1.HealingCreatureFactory()
        transf_factory = ex1.TransformCreatureFactory()
        normal_strat = ex2.NormalStrategy()
        aggr_strat = ex2.AggressiveStrategy()
        def_strat = ex2.DefensiveStrategy()

        print("Tournament 0 (basic)")
        opps = [(flame_factory, normal_strat), (heal_factory, def_strat)]
        battle(opps)
        print()

        print("Tournament 1 (error)")
        opps2 = [(flame_factory, aggr_strat), (heal_factory, def_strat)]
        battle(opps2)
        print()

        print("Tournament 2 (multiple)")
        opps3 = [(aqua_factory, normal_strat),
                 (heal_factory, def_strat),
                 (transf_factory, aggr_strat)]
        battle(opps3)
    except ex2.StrategyError as error:
        print(error)
