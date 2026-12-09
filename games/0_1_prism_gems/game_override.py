"""Overrides for state that is specific to this game."""

from game_events import update_grid_mult_event
from game_executables import GameExecutables


class GameStateOverride(GameExecutables):
    """Resets multiplier spots at game and feature boundaries."""

    def reset_book(self):
        super().reset_book()
        self.reset_grid_mults()

    def reset_fs_spin(self):
        super().reset_fs_spin()
        self.reset_grid_mults()
        update_grid_mult_event(self)

    def assign_special_sym_function(self):
        self.special_symbol_functions = {}

    def check_repeat(self) -> None:
        """Reject outcomes that do not match their assigned criteria."""
        if not self.repeat:
            win_criteria = self.get_current_betmode_distributions().get_win_criteria()
            if win_criteria is not None and self.final_win != win_criteria:
                self.repeat = True

            if (
                self.get_current_distribution_conditions()["force_freegame"]
                and not self.triggered_freegame
            ):
                self.repeat = True

            if self.win_manager.running_bet_win == 0 and self.criteria != "0":
                self.repeat = True

        self.repeat_count += 1
        self.check_current_repeat_count()
