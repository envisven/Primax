from __future__ import annotations

from typing import ClassVar
from geometry.Vector3D import Vector3D


class Entity:
    """
    Base class representing a physical entity
    within the simulation.
    """

    next_id: ClassVar[int] = 0 #by using ClassVar we explicitly declare that it's a class level variable
                               #ClassVar is mostly a marker Annotation, it doesn't enforce anything

    def __init__(self, position: Vector3D, radius: float):
        self.id: int = Entity.next_id
        Entity.next_id += 1

        self.position: Vector3D = position
        self.radius: float = radius


