from entities.MovableEntity import MovableEntity
from geometry.Vector3D import Vector3D


class Agent(MovableEntity):
    """
    Represents an MovableEntity within the simulation,
    capable of movement and that requires energy to sustain itself
    """

    def __init__(self, position: Vector3D, radius: float, mass: float = 1.0, max_energy: float = 100.0):
        super().__init__(position, radius, mass)

        if max_energy <= 0:
            raise ValueError("Maximum energy must be positive")

        self.max_energy: float = max_energy
        """
        Represents the maximum amount of energy that the Agent can hold
        """

        self.energy: float = max_energy
        """
        Represents the current energy reserves of the Agent
        """

        self.age: float = 0.0
        """
        Total time the organism has been alive (measured in seconds)
        """

    def is_alive(self) -> bool:
        """
        Determines whether the organism is alive.
        :return: True if the organism has remaining energy,False otherwise.
        """
        return self.energy > 0