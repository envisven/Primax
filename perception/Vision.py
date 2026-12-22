from math import cos, radians

from environment.World import World
from entities.Agent import Agent
from entities.Entity import Entity
from geometry.Vector3D import Vector3D


class Vision:
    """
    class tasked with processing the visual information of an agent.
    """

    @staticmethod
    def can_see(
            world: World,
            observer: Agent,
            target: Entity,     #by making target Entity, we can end up specifying both a Resource and another Agent (that ends up being a herbivore)
            vision_range: float,vision_width: float) -> bool:


        if observer.id == target.id:
            return False

        displacement: Vector3D = world.displacement(observer.position, target.position)

        distance: float = displacement.magnitude()

        if distance > vision_range: return False

        if distance == 0: return True

        direction: Vector3D = displacement.normalize()

        alignment: float = observer.orientation.dot_product( direction )

        minimum_alignment: float = cos( radians(vision_width / 2))

        return alignment >= minimum_alignment