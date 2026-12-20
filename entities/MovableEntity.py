from entities.Entity import Entity
from geometry.Vector3D import Vector3D


class MovableEntity(Entity):
    """
    represents a physical entity capable to move
    """

    def __init__(self,position: Vector3D,radius: float,mass: float = 1.0):
        super().__init__(position, radius)

        if mass <= 0: raise ValueError("Mass must be positive")

        self.mass: float = mass
        """
        the current mass of the entity
        """
        self.velocity: Vector3D = Vector3D(0, 0, 0)         # m / s
        """
        the current speed of the entity
        """
        self.acceleration: Vector3D = Vector3D(0, 0, 0)     # m / s^2
        """
        the acceleration the entity is experiencing at a certain moment, by default its 0
        """

    def apply_force(self, force: Vector3D) -> None:
        """
        applies a force to  the current acceleration
        :param force: an applied force upon a body, slowed down by the bodies weight
        """
        self.acceleration += force * (1 / self.mass)

    def update(self, dt: float) -> None:
        """
        update the position and velocity of the entity
        :param dt: defines how much each step in the simulation advances the time (in the simulation), it must be greater than 0
        """
        self.velocity += self.acceleration * dt     #   New velocity (m / s) = current velocity + change in velocity
        self.position += self.velocity * dt         #   New position (m)     = current position + displacement

        """
        the idea all together is to create 1 / dt straight lines per second, the smaller dt is, the more 
        simulations per second, this way we create a curved line from several straight lines
        
        granularity depends on the value of dt
        we are using the formulae of "Semi-implicit Euler" (it has a computation cost similar to Explicit Euler, there
        are better methods, but their computational cost and overall complexity is also higher
        """

        self.acceleration = Vector3D(0, 0, 0)       #                (m / s^2)

