"""Game state and event flow for one Última Ronda outcome."""

from game_override import GameStateOverride


class GameState(GameStateOverride):
    """Run base-game rounds and the 10-spin free-game feature."""

    def run_spin(self, sim, simulation_seed=None) -> None:
        self.reset_seed(sim)
        self.repeat = True
        while self.repeat:
            self.reset_book()
            self.draw_board()
            self.evaluate_lines_board()

            self.win_manager.update_gametype_wins(self.gametype)
            if self.check_fs_condition() and self.check_freespin_entry():
                self.run_freespin_from_base()

            self.evaluate_finalwin()
            self.check_repeat()

        self.imprint_wins()

    def run_freespin(self) -> None:
        self.reset_fs_spin()
        while self.fs < self.tot_fs and not self.wincap_triggered:
            self.update_freespin()
            self.draw_board()
            self.accumulate_freegame_multipliers()
            self.evaluate_lines_board()
            self.win_manager.update_gametype_wins(self.gametype)

        self.end_freespin()
