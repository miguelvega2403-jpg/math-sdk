"""Game-specific configuration for Última Ronda."""

import os

from src.config.betmode import BetMode
from src.config.config import Config
from src.config.distributions import Distribution


class GameConfig(Config):
    """Configuration for the 5x5, 19-line Última Ronda game."""

    def __init__(self):
        super().__init__()
        self.game_id = "ultima_ronda"
        self.provider_number = 0
        self.working_name = "Última Ronda"
        self.wincap = 10_000
        self.win_type = "lines"
        self.rtp = 0.962
        self.construct_paths()

        self.num_reels = 5
        self.num_rows = [5] * self.num_reels
        self.include_padding = True

        self.paytable = {
            (3, "L1"): 0.1, (4, "L1"): 0.3, (5, "L1"): 0.8,
            (3, "L2"): 0.1, (4, "L2"): 0.3, (5, "L2"): 1.0,
            (3, "L3"): 0.2, (4, "L3"): 0.4, (5, "L3"): 1.2,
            (3, "L4"): 0.2, (4, "L4"): 0.5, (5, "L4"): 1.6,
            (3, "H1"): 0.3, (4, "H1"): 0.8, (5, "H1"): 2.1,
            (3, "H2"): 0.4, (4, "H2"): 1.1, (5, "H2"): 3.2,
            (3, "H3"): 0.5, (4, "H3"): 1.6, (5, "H3"): 5.3,
            (3, "H4"): 0.8, (4, "H4"): 2.7, (5, "H4"): 10.6,
        }

        self.paylines = {
            0: [0, 0, 0, 0, 0],
            1: [1, 1, 1, 1, 1],
            2: [2, 2, 2, 2, 2],
            3: [3, 3, 3, 3, 3],
            4: [4, 4, 4, 4, 4],
            5: [0, 1, 2, 3, 4],
            6: [4, 3, 2, 1, 0],
            7: [1, 0, 1, 0, 1],
            8: [3, 4, 3, 4, 3],
            9: [1, 2, 3, 2, 1],
            10: [3, 2, 1, 2, 3],
            11: [0, 1, 1, 1, 0],
            12: [4, 3, 3, 3, 4],
            13: [1, 2, 3, 4, 3],
            14: [3, 2, 1, 0, 1],
            15: [0, 0, 1, 2, 3],
            16: [4, 4, 3, 2, 1],
            17: [2, 1, 0, 0, 1],
            18: [2, 3, 4, 3, 2],
        }

        self.special_symbols = {
            "wild": ["W"],
            "scatter": ["S"],
            "multiplier": ["W"],
        }
        self.freespin_triggers = {
            self.basegame_type: {3: 10, 4: 10, 5: 10},
            self.freegame_type: {},
        }
        self.anticipation_triggers = {
            self.basegame_type: 2,
            self.freegame_type: 3,
        }

        reel_files = {"BR0": "BR0.csv", "FR0": "FR0.csv"}
        self.reels = {
            reel_id: self.read_reels_csv(os.path.join(self.reels_path, filename))
            for reel_id, filename in reel_files.items()
        }
        self.padding_reels = {
            self.basegame_type: self.reels["BR0"],
            self.freegame_type: self.reels["FR0"],
        }

        multiplier_values = {
            self.basegame_type: {2: 100, 3: 65, 4: 40, 5: 25, 10: 10, 25: 4, 50: 1, 100: 1},
            self.freegame_type: {2: 100, 3: 65, 4: 40, 5: 25, 10: 10, 25: 4, 50: 1, 100: 1},
        }

        def distribution_conditions(force_freegame: bool) -> dict:
            return {
                "reel_weights": {
                    self.basegame_type: {"BR0": 1},
                    self.freegame_type: {"FR0": 1},
                },
                "scatter_triggers": {3: 50, 4: 15, 5: 2},
                "mult_values": multiplier_values,
                "force_freegame": force_freegame,
            }

        self.bet_modes = [
            BetMode(
                name="base",
                cost=1.0,
                rtp=self.rtp,
                max_win=self.wincap,
                auto_close_disabled=False,
                is_feature=True,
                is_buybonus=False,
                distributions=[
                    Distribution(
                        criteria="freegame",
                        quota=0.005,
                        conditions=distribution_conditions(force_freegame=True),
                    ),
                    Distribution(
                        criteria="0",
                        quota=0.4,
                        win_criteria=0.0,
                        conditions=distribution_conditions(force_freegame=False),
                    ),
                    Distribution(
                        criteria="basegame",
                        quota=0.595,
                        conditions=distribution_conditions(force_freegame=False),
                    ),
                ],
            ),
            BetMode(
                name="bonus",
                cost=100.0,
                rtp=self.rtp,
                max_win=self.wincap,
                auto_close_disabled=False,
                is_feature=False,
                is_buybonus=True,
                distributions=[
                    Distribution(
                        criteria="freegame",
                        quota=1.0,
                        conditions=distribution_conditions(force_freegame=True),
                    ),
                ],
            ),
        ]
