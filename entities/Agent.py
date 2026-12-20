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

    def consume_energy(self, amount: float) -> None:
        """
        Reduces the energy of the entity by the specified amount.
        Note : energy cannot be negative

        :param amount: amount of energy consumed
        """

        if amount < 0:
            raise ValueError("Energy consumption cannot be negative")

        self.energy = max(0.0, self.energy - amount)

    def restore_energy(self, amount: float) -> None:
        """
        Restores the energy of the entity by the specified amount.

        Energy cannot exceed its maximum storage capacity.
        Dead organisms cannot restore energy.

        :param amount: amount of energy restored
        """

        if amount < 0:
            raise ValueError("Energy restoration cannot be negative")

        if not self.is_alive(): #because that means its dead
            return

        self.energy = min(self.max_energy, self.energy + amount)

    def update_biology(self, dt : float, basal_metabolic_rate : float, movement_energy_cost : float) -> None:

        if not self.is_alive(): return  #if it's dead there is no point in updating its internal state

        self.age += dt

        basal_consumption : float = basal_metabolic_rate * dt

        speed : float = self.velocity.magnitude()
        """
        the current speed of the entity
        """

        movement_consumption : float= movement_energy_cost * speed * dt
        """
        additional cost associated with moving around, proportional with the speed
        """

        total_consumption : float = basal_consumption + movement_consumption
        """
        total consumption of the entity
        """

        self.consume_energy(total_consumption)


















