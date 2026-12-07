"""Reusable game actions for Última Ronda."""

from game_calculations import GameCalculations
from src.calculations.lines import Lines
from src.events.events import update_global_mult_event


class GameExecutables(GameCalculations):
    """Evaluate line wins and accumulate free-game multipliers."""

    def evaluate_lines_board(self) -> None:
        multiplier_method = "symbol" if self.gametype == self.config.basegame_type else "global"
        self.win_data = Lines.get_lines(
            self.board,
            self.config,
            multiplier_method=multiplier_method,
            global_multiplier=self.global_multiplier,
        )
        Lines.record_lines_wins(self)
        self.win_manager.update_spinwin(self.win_data["totalWin"])
        Lines.emit_linewin_events(self)

    def accumulate_freegame_multipliers(self) -> None:
        """Add each Wild on this free-spin board to the persistent feature multiplier."""
        self.global_multiplier += sum(
            symbol.get_attribute("multiplier")
            for reel in self.board
            for symbol in reel
            if symbol.check_attribute("wild")
        )
        update_global_mult_event(self)
