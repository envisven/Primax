from dataclasses import dataclass
from typing import Annotated

from constraint.NonNegative import NonNegative
from constraint.Validate import validate


@validate
@dataclass
class SimulationState:
    """
    stores the current state of the simulation at a given moment in time, it doesn't know the state evolves
    contains dynamic information that changes as the simulation progresses
    """

    currentTime : Annotated[float, NonNegative] = 0.0
    """
    total elapsed time within the simulation, measured in seconds.
    
    currentTime = currentStep * dt
    """
    currentStep : Annotated[int, NonNegative] = 0
    """
    number of simulation steps that have been completed since initialization.
    """