"""Tests for Mi Juego Cluster's multiplier spots."""

import sys
from pathlib import Path
from types import SimpleNamespace

from src.calculations.cluster import Cluster
from src.calculations.symbol import SymbolStorage
from src.state.books import Book

GAME_DIR = Path(__file__).resolve().parents[2] / "games" / "0_1_mi_juego_cluster"
sys.path.insert(0, str(GAME_DIR))

from game_executables import GameExecutables
from game_calculations import GameCalculations
from game_override import GameStateOverride


class ConcreteGameExecutables(GameExecutables):
    def assign_special_sym_function(self):
        pass

    def run_spin(self, sim, simulation_seed=None):
        pass

    def run_freespin(self):
        pass


class ConcreteGameStateOverride(GameStateOverride):
    def run_spin(self, sim, simulation_seed=None):
        pass

    def run_freespin(self):
        pass


def make_game_state(game_class=ConcreteGameExecutables):
    """Create the minimum state required by multiplier-spot methods."""
    state = game_class.__new__(game_class)
    state.config = SimpleNamespace(
        num_reels=7,
        num_rows=[7] * 7,
        maximum_board_mult=128,
        basegame_type="basegame",
        freegame_type="freegame",
    )
    state.position_multipliers = [[0] * 7 for _ in range(7)]
    state.win_data = {
        "totalWin": 1,
        "wins": [
            {"positions": [{"reel": 2, "row": 4}]},
            {"positions": [{"reel": 2, "row": 4}]},
        ],
    }
    state.book = Book(1, "test")
    return state


def test_spots_start_at_x2_double_and_cap_at_x128():
    state = make_game_state()

    state.update_grid_mults()
    assert state.position_multipliers[2][4] == 2

    state.update_grid_mults()
    assert state.position_multipliers[2][4] == 4

    for _ in range(10):
        state.update_grid_mults()
    assert state.position_multipliers[2][4] == 128


def test_spots_persist_between_free_spins_and_reset_at_feature_start():
    state = make_game_state(ConcreteGameStateOverride)
    state.position_multipliers[2][4] = 16
    state.fs = 0
    state.tot_fs = 5
    state.win_manager = SimpleNamespace(reset_spin_win=lambda: None)

    state.update_freespin()
    assert state.position_multipliers[2][4] == 16

    state.reset_fs_spin()
    assert state.position_multipliers == [[0] * 7 for _ in range(7)]


def test_only_orthogonally_connected_clusters_of_five_or_more_pay():
    config = SimpleNamespace(
        paytable={(5, "H1"): 2.5},
        special_symbols={},
    )
    storage = SymbolStorage(config, ["H1", "L1"])
    board = [[storage.create_symbol("L1") for _ in range(7)] for _ in range(7)]
    for reel, row in ((1, 1), (2, 1), (3, 1), (3, 2), (4, 2)):
        board[reel][row] = storage.create_symbol("H1")

    multipliers = [[0] * 7 for _ in range(7)]
    multipliers[1][1] = 2
    _, wins = GameCalculations.evaluate_clusters_with_grid(
        None,
        config,
        board,
        Cluster.get_clusters(board),
        multipliers,
    )
    assert wins["totalWin"] == 5.0
    assert wins["wins"][0]["clusterSize"] == 5
    assert wins["wins"][0]["meta"]["clusterMult"] == 2

    diagonal_board = [[storage.create_symbol("L1") for _ in range(7)] for _ in range(7)]
    for reel, row in ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4)):
        diagonal_board[reel][row] = storage.create_symbol("H1")
    _, diagonal_wins = GameCalculations.evaluate_clusters_with_grid(
        None,
        config,
        diagonal_board,
        Cluster.get_clusters(diagonal_board),
        multipliers,
    )
    assert diagonal_wins["totalWin"] == 0
    assert diagonal_wins["wins"] == []
