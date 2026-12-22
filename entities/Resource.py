from entities.Entity import Entity
from geometry.Vector3D import Vector3D


class Resource(Entity):
    """represents a static source of energy inside the simulation"""

    def __init__(self, position : Vector3D, radius , energy : float):
        super().__init__(position, radius)
        if energy <= 0: raise ValueError("Resource energy must be positive")

        self.energy : float = energy
        """
        remaining amount of energy available for Agent-s
        """

    def is_depleted(self) -> bool:
        """
        Determines weather a resource has run out or not
        :return: True if no energy remains
        """
        return self.energy <= 0

    def extract_energy(self, amount: float) -> float:
        """
        Extracts energy from the source without exceeding the
        maximum amount of it that remains

        :param ammount: requested amount of energy
        :return: actual amount of energy extracted
        """

        if amount < 0: raise ValueError("Extracted energy cant be negative")

        extracted_energy: float = min(
            #it can at never extract more than the amount of resources that are present
            #reason of why we do a min between the requested amount and the available resources
            amount,
            self.energy
        )
        self.energy -= extracted_energy
        return extracted_energy