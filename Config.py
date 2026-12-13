from dataclasses import dataclass
from typing import Annotated



from Constraint.Positive import Positive
from Constraint.Validate import validate


@validate
@dataclass
class Config:
    """
    defines the rules and parameters of the simulation
    no constructor is required as @dataclass already provides it
    """

    dt : Annotated[float, Positive] = 0.05
    """
    defines how match each step in the simulation advances the time (in the simulation)
    it must be greater than 0
    """

    simulationDuration : Annotated[float, Positive] = 1.0
    """
    defines for how long the simulation will be running (in seconds)
    it must be greater than 0
    """