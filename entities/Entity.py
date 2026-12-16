from __future__ import annotations

from typing import ClassVar
from geometry.Vector3D import Vector3D


class Entity:
    """
    Base class representing a physical entity
    within the simulation.
    """

    next_id: ClassVar[int] = 0 #by using ClassVar we explicitly declare that it's a class level variable

    def __init__(self, position: Vector3D, radius: float):
        self.id: int = Entity.next_id
        Entity.next_id += 1

        self.position: Vector3D = position
        self.radius: float = radius

    def collides_with(self, other: Entity) -> bool:
        """
        Determines whether two spherical entities overlap or touch.

        :param other: another entity
        :return: True if the entities collide, False otherwise
        """
        return self.position.distance_to(other.position) <= self.radius + other.radius