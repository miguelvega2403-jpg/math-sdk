"""RTP allocation for the two bet modes."""

from optimization_program.optimization_config import (
    ConstructConditions,
    ConstructParameters,
    ConstructScaling,
    verify_optimization_input,
)


class OptimizationSetup:
    """Defines optimization targets that sum to the 96% mode RTP."""

    def __init__(self, game_config):
        mode_wincap = {mode.get_name(): mode.get_wincap() for mode in game_config.bet_modes}
        self.game_config = game_config
        self.game_config.opt_params = {
            "base": {
                "conditions": {
                    "wincap": ConstructConditions(
                        rtp=0.001,
                        av_win=mode_wincap["base"],
                        search_conditions=mode_wincap["base"],
                    ).return_dict(),
                    "0": ConstructConditions(
                        rtp=0.0,
                        av_win=0.0,
                        hr=2.5,
                        search_conditions=0,
                    ).return_dict(),
                    "freegame": ConstructConditions(
                        rtp=0.359,
                        hr=2,
                        search_conditions={"symbol": "scatter"},
                    ).return_dict(),
                    "basegame": ConstructConditions(rtp=0.600, hr="x").return_dict(),
                },
                "scaling": ConstructScaling(
                    [
                        {
                            "criteria": "basegame",
                            "scale_factor": 1.2,
                            "win_range": (1, 10),
                            "probability": 1.0,
                        },
                        {
                            "criteria": "freegame",
                            "scale_factor": 0.8,
                            "win_range": (100, 1000),
                            "probability": 1.0,
                        },
                    ]
                ).return_dict(),
                "parameters": ConstructParameters(
                    num_show=5000,
                    num_per_fence=10000,
                    min_m2m=4,
                    max_m2m=8,
                    pmb_rtp=1.0,
                    sim_trials=5000,
                    test_spins=[50, 100, 200],
                    test_weights=[0.3, 0.4, 0.3],
                    score_type="rtp",
                ).return_dict(),
            },
            "bonus": {
                "conditions": {
                    "wincap": ConstructConditions(
                        rtp=0.001,
                        av_win=mode_wincap["bonus"],
                        search_conditions=mode_wincap["bonus"],
                    ).return_dict(),
                    "freegame": ConstructConditions(rtp=0.959, hr="x").return_dict(),
                },
                "scaling": ConstructScaling(
                    [
                        {
                            "criteria": "freegame",
                            "scale_factor": 0.8,
                            "win_range": (100, 1000),
                            "probability": 1.0,
                        }
                    ]
                ).return_dict(),
                "parameters": ConstructParameters(
                    num_show=5000,
                    num_per_fence=10000,
                    min_m2m=4,
                    max_m2m=8,
                    pmb_rtp=1.0,
                    sim_trials=5000,
                    test_spins=[10, 20, 50],
                    test_weights=[0.6, 0.2, 0.2],
                    score_type="rtp",
                ).return_dict(),
            },
        }
        verify_optimization_input(self.game_config, self.game_config.opt_params)
