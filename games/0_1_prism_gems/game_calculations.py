"""Game-specific cluster payout calculations."""

from src.calculations.board import Board
from src.calculations.cluster import Cluster
from src.config.config import Config
from src.executables.executables import Executables


class GameCalculations(Executables):
    """Evaluates cluster wins with position multipliers."""

    def evaluate_clusters_with_grid(
        self,
        config: Config,
        board: Board,
        clusters: dict,
        pos_mult_grid: list,
        global_multiplier: int = 1,
        return_data: dict | None = None,
    ) -> tuple:
        """Calculate wins using the sum of active position multipliers in each cluster."""
        if return_data is None:
            return_data = {"totalWin": 0, "wins": []}

        total_win = 0.0
        for symbol, symbol_clusters in clusters.items():
            for cluster in symbol_clusters:
                cluster_size = len(cluster)
                base_win = config.paytable.get((cluster_size, symbol))
                if base_win is None:
                    continue

                cluster_multiplier = max(
                    sum(pos_mult_grid[reel][row] for reel, row in cluster),
                    1,
                )
                win = base_win * cluster_multiplier * global_multiplier
                positions = [{"reel": reel, "row": row} for reel, row in cluster]
                overlay = Cluster.get_central_cluster_position(positions)

                return_data["wins"].append(
                    {
                        "symbol": symbol,
                        "clusterSize": cluster_size,
                        "win": win,
                        "positions": positions,
                        "meta": {
                            "globalMult": global_multiplier,
                            "clusterMult": cluster_multiplier,
                            "winWithoutMult": base_win,
                            "overlay": {"reel": overlay[0], "row": overlay[1]},
                        },
                    }
                )

                for reel, row in cluster:
                    board[reel][row].explode = True
                total_win += win

        return_data["totalWin"] += total_win
        return board, return_data
