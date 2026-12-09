"""Simulation flow for Mi Juego Cluster."""

from game_events import update_grid_mult_event
from game_override import GameStateOverride


class GameState(GameStateOverride):
    """Runs base-game spins and sticky free-spin rounds."""

    def _evaluate_tumble_sequence(self):
        self.get_clusters_update_wins()
        self.emit_tumble_win_events()
        self.update_grid_mults()

        while self.win_data["totalWin"] > 0 and not self.wincap_triggered:
            self.tumble_game_board()
            self.get_clusters_update_wins()
            self.emit_tumble_win_events()
            self.update_grid_mults()

        self.set_end_tumble_event()
        self.win_manager.update_gametype_wins(self.gametype)

    def run_spin(self, sim, simulation_seed=None):
        self.reset_seed(sim, seed_override=simulation_seed)
        self.repeat = True
        while self.repeat:
            self.reset_book()
            self.draw_board()
            update_grid_mult_event(self)
            self._evaluate_tumble_sequence()

            if self.gametype == self.config.basegame_type:
                self.reset_grid_mults()
                update_grid_mult_event(self)
                if (
                    not self.wincap_triggered
                    and self.check_fs_condition()
                    and self.check_freespin_entry()
                ):
                    self.run_freespin_from_base()

            self.evaluate_finalwin()
            self.check_repeat()

        self.imprint_wins()

    def run_freespin(self):
        self.reset_fs_spin()
        while self.fs < self.tot_fs and not self.wincap_triggered:
            self.update_freespin()
            self.draw_board()
            update_grid_mult_event(self)
            self._evaluate_tumble_sequence()

            if not self.wincap_triggered and self.check_fs_condition():
                self.update_fs_retrigger_amt()

        self.end_freespin()
        self.reset_grid_mults()
        update_grid_mult_event(self)
