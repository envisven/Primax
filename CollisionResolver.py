from World import World
from entities.Entity import Entity
from entities.MovableEntity import MovableEntity
from geometry.Vector3D import Vector3D


class CollisionResolver:
    """
    class tasked with separating two entities that are overlapping,
    it accounts for the mass of the two entities colliding
    """

    @staticmethod
    def resolve_position(world: World, first: Entity, second: Entity) -> None:

        displacement : Vector3D = world.displacement(first.position,second.position)
        """
        vector that connects the center of the first entity with the vector of the second one
        example : imagine both entities as circles and displacement as a straight line connecting their centers
        """

        distance = displacement.magnitude()
        """
        the magnitude of the displacement vector 
        (witch connects the center of the first entity with the vector of the second one)
        """
        penetration = first.radius + second.radius - distance
        """
        amount of overlap between two entities (measured in u (example : meters))
        """

        if penetration <= 0: return

        normal : Vector3D #we predeclare the variable to centralize the docstring, no real reason as we will pass it a value afterward anyway
        """
        direction of the displacement vector, its magnitude is 1
        """

        if distance == 0:
            normal = Vector3D(1, 0, 0)
            #if both vectors take up exactly the same space, we cant compare them (as we cant divide by 0)

        else:
            normal = displacement.normalize()

        #the idea here is to move more the objects with a smaller mass and less the ones with a bigger mass
        #if the object is not a MovableEntity we don't want it to be able to move, reason of why we return 0.0

        inverse_mass_first = (1 / first.mass if isinstance(first, MovableEntity) else 0.0)
        inverse_mass_second = (1 / second.mass if isinstance(second, MovableEntity) else 0.0)

        total_inverse_mass = (inverse_mass_first + inverse_mass_second)

        if total_inverse_mass == 0: return

        correction = normal * (penetration / total_inverse_mass)

        if isinstance(first, MovableEntity):
            first.position -= correction * inverse_mass_first
            world.enforce_boundaries(first)

        if isinstance(second, MovableEntity):
            second.position += correction * inverse_mass_second
            world.enforce_boundaries(second)

    @staticmethod
    def resolve_velocity(world: World, first: Entity, second: Entity, restitution: float = 0.1) -> None:

        displacement = world.displacement(first.position, second.position)

        distance = displacement.magnitude()

        if distance == 0:
            normal = Vector3D(1, 0, 0)
        else:
            normal = displacement.normalize()

        velocity_first = (first.velocity if isinstance(first, MovableEntity) else Vector3D(0, 0, 0))
        velocity_second = (second.velocity if isinstance(second, MovableEntity) else Vector3D(0, 0, 0))

        relative_velocity = velocity_second - velocity_first

        normal_velocity = relative_velocity.dot_product(normal)

        if normal_velocity >= 0: return

        inverse_mass_first = (1 / first.mass if isinstance(first, MovableEntity) else 0.0)
        inverse_mass_second = (1 / second.mass if isinstance(second, MovableEntity) else 0.0)

        total_inverse_mass = inverse_mass_first + inverse_mass_second

        if total_inverse_mass == 0:return

        impulse_magnitude = (-(1 + restitution) * normal_velocity / total_inverse_mass)

        impulse = normal * impulse_magnitude

        if isinstance(first, MovableEntity):
            first.velocity -= impulse * inverse_mass_first

        if isinstance(second, MovableEntity):
            second.velocity += impulse * inverse_mass_second