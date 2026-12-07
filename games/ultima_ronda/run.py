"""Run Última Ronda simulations when explicitly enabled."""

from game_config import GameConfig
from game_optimization import OptimizationSetup
from gamestate import GameState
from optimization_program.run_script import OptimizationExecution
from src.state.run_sims import create_books
from src.write_data.write_configs import generate_configs


if __name__ == "__main__":
    num_threads = 1
    rust_threads = 20
    batch_size = 5000

    config = GameConfig()
    gamestate = GameState(config)

    num_sim_args = {"base": int(1e5), "bonus": int(1e5)}
    run_simulations = False
    run_optimization = False

    if run_simulations or run_optimization:
        OptimizationSetup(config)

    if run_simulations:
        create_books(
            gamestate,
            config,
            num_sim_args,
            batch_size=batch_size,
            threads=num_threads,
            compress=True,
            profiling=False,
        )

    if run_optimization:
        generate_configs(gamestate)
        OptimizationExecution().run_all_modes(config, list(num_sim_args), rust_threads)
        generate_configs(gamestate)

    if not run_simulations and not run_optimization:
        print("Última Ronda configuration loaded; simulations are disabled.")
