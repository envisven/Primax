from dataclasses import dataclass
from typing import Annotated

from World import World


@dataclass
class SimulationState:
    """
    stores the current state of the simulation at a given moment in time, it doesn't know how the state evolves,
    contains dynamic information that changes as the simulation progresses
    """

    world: World

    currentTime : float = 0.0
    """
    total elapsed time within the simulation, measured in seconds.
    
    currentTime = currentStep * dt
    """
    currentStep : int = 0
    """
    number of simulation steps that have been completed since initialization.
    """

