"""Game-specific state overrides for Última Ronda."""

from game_executables import GameExecutables
from src.calculations.statistics import get_random_outcome


class GameStateOverride(GameExecutables):
    """Assign Wild multipliers using the active bet-mode distribution."""

    def assign_special_sym_function(self) -> None:
        self.special_symbol_functions = {"W": [self.assign_multiplier]}

    def assign_multiplier(self, symbol) -> None:
        multiplier = get_random_outcome(
            self.get_current_distribution_conditions()["mult_values"][self.gametype]
        )
        symbol.assign_attribute({"multiplier": multiplier})
