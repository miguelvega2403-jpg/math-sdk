"""Game-specific executable actions."""

from game_calculations import GameCalculations
from game_events import update_grid_mult_event
from src.calculations.cluster import Cluster
from src.events.events import update_freespin_event


class GameExecutables(GameCalculations):
    """Combines cluster evaluation and multiplier-spot updates."""

    def reset_grid_mults(self):
        """Clear all marked multiplier positions."""
        self.position_multipliers = [
            [0 for _ in range(self.config.num_rows[reel])]
            for reel in range(self.config.num_reels)
        ]

    def update_grid_mults(self):
        """Mark winning positions and double their value up to the configured cap."""
        if self.win_data["totalWin"] <= 0:
            return

        winning_positions = {
            (position["reel"], position["row"])
            for win in self.win_data["wins"]
            for position in win["positions"]
        }
        for reel, row in winning_positions:
            current_value = self.position_multipliers[reel][row]
            if current_value == 0:
                self.position_multipliers[reel][row] = 2
            else:
                self.position_multipliers[reel][row] = min(
                    current_value * 2,
                    self.config.maximum_board_mult,
                )
        update_grid_mult_event(self)

    def get_clusters_update_wins(self):
        """Evaluate current board clusters and update the win manager."""
        clusters = Cluster.get_clusters(self.board, "wild")
        self.board, self.win_data = self.evaluate_clusters_with_grid(
            config=self.config,
            board=self.board,
            clusters=clusters,
            pos_mult_grid=self.position_multipliers,
            global_multiplier=self.global_multiplier,
        )
        Cluster.record_cluster_wins(self)
        self.win_manager.update_spinwin(self.win_data["totalWin"])
        self.win_manager.tumble_win = self.win_data["totalWin"]

    def update_freespin(self) -> None:
        """Advance the free-spin counter without clearing feature multiplier spots."""
        self.fs += 1
        update_freespin_event(self)
        self.win_manager.reset_spin_win()
        self.tumble_win = 0
        self.win_data = {"totalWin": 0, "wins": []}
