from dataclasses import dataclass



@dataclass
class Config:
    """
    defines the rules and parameters of the simulation
    contains static information about the simulation
    """

    dt : float = 0.05
    """
    defines how match each step in the simulation advances the time (in the simulation)
    it must be greater than 0
    """

    simulationDuration : float = 1.0
    """
    defines for how long the simulation will be running (in seconds)
    it must be greater than 0
    """

    worldWidth: int = 100
    """
    defines the width of the simulation
    """

    worldHeight: int = 100
    """
    defines the height of the simulation
    """