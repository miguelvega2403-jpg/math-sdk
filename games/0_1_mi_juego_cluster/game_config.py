"""Configuration for the Mi Juego Cluster slot game."""

import os

from src.config.betmode import BetMode
from src.config.config import Config
from src.config.distributions import Distribution


class GameConfig(Config):
    """Game-specific configuration."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        super().__init__()
        self.game_id = "0_1_mi_juego_cluster"
        self.provider_number = 0
        self.working_name = "Mi Juego Cluster"
        self.game_name = "mi_juego_cluster"
        self.wincap = 5000.0
        self.win_type = "cluster"
        self.rtp = 0.96
        self.construct_paths()

        self.num_reels = 7
        self.num_rows = [7] * self.num_reels

        size_ranges = ((5, 5), (6, 7), (8, 10), (11, 15), (16, 24), (25, 49))
        symbol_pays = {
            "H1": (0.3, 0.5, 1.2, 2.5, 6.0, 250.0),
            "H2": (0.2, 0.4, 1.0, 2.0, 5.0, 180.0),
            "H3": (0.2, 0.3, 0.8, 1.6, 4.0, 140.0),
            "L1": (0.1, 0.3, 0.6, 1.2, 3.0, 100.0),
            "L2": (0.1, 0.2, 0.5, 1.0, 2.5, 80.0),
            "L3": (0.1, 0.2, 0.4, 0.8, 2.0, 60.0),
            "L4": (0.1, 0.2, 0.3, 0.6, 1.5, 40.0),
        }
        pay_group = {
            (size_range, symbol): pays[index]
            for symbol, pays in symbol_pays.items()
            for index, size_range in enumerate(size_ranges)
        }
        self.paytable = self.convert_range_table(pay_group)

        self.include_padding = True
        self.special_symbols = {"scatter": ["S"]}
        self.freespin_triggers = {
            self.basegame_type: {3: 8, 4: 10, 5: 12, 6: 15, 7: 18},
            self.freegame_type: {3: 5, 4: 7, 5: 9, 6: 12, 7: 15},
        }
        self.anticipation_triggers = {
            gametype: min(triggers) - 1 for gametype, triggers in self.freespin_triggers.items()
        }
        self.maximum_board_mult = 128

        reel_files = {"BR0": "BR0.csv", "FR0": "FR0.csv", "WCAP": "WCAP.csv"}
        self.reels = {
            reel_id: self.read_reels_csv(os.path.join(self.reels_path, filename))
            for reel_id, filename in reel_files.items()
        }

        scatter_triggers = {3: 40, 4: 30, 5: 20, 6: 8, 7: 2}
        base_reels = {self.basegame_type: {"BR0": 1}}
        feature_reels = {
            self.basegame_type: {"BR0": 1},
            self.freegame_type: {"FR0": 1},
        }
        wincap_reels = {
            self.basegame_type: {"BR0": 1},
            self.freegame_type: {"FR0": 1, "WCAP": 5},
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
                        criteria="wincap",
                        quota=0.001,
                        win_criteria=self.wincap,
                        conditions={
                            "reel_weights": wincap_reels,
                            "scatter_triggers": scatter_triggers,
                            "force_wincap": True,
                            "force_freegame": True,
                        },
                    ),
                    Distribution(
                        criteria="freegame",
                        quota=0.099,
                        conditions={
                            "reel_weights": feature_reels,
                            "scatter_triggers": scatter_triggers,
                            "force_wincap": False,
                            "force_freegame": True,
                        },
                    ),
                    Distribution(
                        criteria="0",
                        quota=0.4,
                        win_criteria=0.0,
                        conditions={
                            "reel_weights": base_reels,
                            "force_wincap": False,
                            "force_freegame": False,
                        },
                    ),
                    Distribution(
                        criteria="basegame",
                        quota=0.5,
                        conditions={
                            "reel_weights": base_reels,
                            "force_wincap": False,
                            "force_freegame": False,
                        },
                    ),
                ],
            ),
            BetMode(
                name="bonus",
                cost=25.0,
                rtp=self.rtp,
                max_win=self.wincap,
                auto_close_disabled=False,
                is_feature=False,
                is_buybonus=True,
                distributions=[
                    Distribution(
                        criteria="wincap",
                        quota=0.001,
                        win_criteria=self.wincap,
                        conditions={
                            "reel_weights": wincap_reels,
                            "scatter_triggers": scatter_triggers,
                            "force_wincap": True,
                            "force_freegame": True,
                        },
                    ),
                    Distribution(
                        criteria="freegame",
                        quota=0.999,
                        conditions={
                            "reel_weights": feature_reels,
                            "scatter_triggers": scatter_triggers,
                            "force_wincap": False,
                            "force_freegame": True,
                        },
                    ),
                ],
            ),
        ]
