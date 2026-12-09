"""Game-specific events."""


UPDATE_GRID = "updateGrid"


def _clone(value):
    if isinstance(value, dict):
        return {key: _clone(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_clone(item) for item in value]
    return value


def update_grid_mult_event(gamestate):
    """Publish the current multiplier value of every board position."""
    gamestate.book.add_event(
        {
            "index": len(gamestate.book.events),
            "type": UPDATE_GRID,
            "gridMultipliers": _clone(gamestate.position_multipliers),
        }
    )
