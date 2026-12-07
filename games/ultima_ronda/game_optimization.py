"""RTP allocation targets for the Última Ronda optimizer."""

from optimization_program.optimization_config import (
    ConstructConditions,
    ConstructParameters,
    ConstructScaling,
    verify_optimization_input,
)


class OptimizationSetup:
    """Provide target RTP allocations for the SDK optimizer."""

    def __init__(self, game_config):
        self.game_config = game_config
        self.game_config.opt_params = {
            "base": {
                "conditions": {
                    "freegame": ConstructConditions(
                        rtp=0.535,
                        hr=200,
                        search_conditions={"symbol": "scatter"},
                    ).return_dict(),
                    "0": ConstructConditions(
                        rtp=0.0,
                        av_win=0.0,
                        search_conditions=0.0,
                    ).return_dict(),
                    "basegame": ConstructConditions(
                        rtp=0.427,
                        hr=3.0,
                    ).return_dict(),
                },
                "scaling": ConstructScaling(
                    [
                        {
                            "criteria": "basegame",
                            "scale_factor": 1.0,
                            "win_range": (1.0, 1.0),
                            "probability": 1.0,
                        },
                        {
                            "criteria": "freegame",
                            "scale_factor": 1.0,
                            "win_range": (1.0, 1.0),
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
                    # The bonus buy guarantees one free-game entry at 100x stake.
                    # The optimizer scales this base-stake RTP by the 100x mode cost.
                    "freegame": ConstructConditions(rtp=0.962, hr=1).return_dict(),
                },
                "scaling": ConstructScaling(
                    [
                        {
                            "criteria": "freegame",
                            "scale_factor": 1.0,
                            "win_range": (1.0, 1.0),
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
                    test_spins=[10, 20, 50],
                    test_weights=[0.6, 0.2, 0.2],
                    score_type="rtp",
                ).return_dict(),
            },
        }
        verify_optimization_input(self.game_config, self.game_config.opt_params)
