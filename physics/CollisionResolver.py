from environment.World import World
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
            normal = displacement * (1 / distance) #witch equals to calling displacement.normalize() but we avoid recalculating magnitude again

        #the idea here is to move more the objects with a smaller mass and less the ones with a bigger mass
        #if the object is not a MovableEntity we don't want it to be able to move, reason of why we make then inverse_mass 0.0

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
    def resolve_velocity(world: World, first: Entity, second: Entity, restitution: float) -> None:
        """
        Should be called when : two entities collide
         It resolves by : applying equal and opposite impulses along the collision normal.

        It Accounts for:
            - Periodic world boundaries.
            - Relative velocity between entities.
            - Mass of each entity.
            - Coefficient of restitution.

        Entities with a smaller mass rebound back more, while Entity-s that are not Movable, will remain unaffected

        No impulse is applied if the Entity-s are already separating or if both entities are not movable.

        Note: This method assumes that a collision has already been detected.

        Note : It modifies velocities but does not correct positional overlaps

        :param world: world containing both entities
        :param first: first colliding entity
        :param second: second colliding entity
        :param restitution: coefficient determining the relative
                            rebound speed along the collision normal
                            (must range between 0 and 1)
        """
        displacement = world.displacement(first.position, second.position)
        """
        vector that connects the center of the first entity with the vector of the second one
        example : imagine both entities as circles and displacement as a straight line connecting their centers
        """

        distance = displacement.magnitude()
        """
        the magnitude of the displacement vector 
        (witch connects the center of the first entity with the vector of the second one)
        """

        normal: Vector3D  # we predeclare the variable to centralize the docstring, no real reason as we will pass it a value afterward anyway
        """
        direction of the displacement vector, its magnitude is 1
        """

        if distance == 0:
            normal = Vector3D(1, 0, 0)
            # if both vectors take up exactly the same space, we cant compare them (as we cant divide by 0)
        else:
            normal = displacement.normalize()

        #we take the speed that both Entities have, if they aren't MovableEntities, their speed will be 0 by default
        velocity_first = (first.velocity if isinstance(first, MovableEntity) else Vector3D(0, 0, 0))
        velocity_second = (second.velocity if isinstance(second, MovableEntity) else Vector3D(0, 0, 0))

        #the speed at witch a body in place or in motion, perceives another body to be moving at
        relative_velocity = velocity_second - velocity_first

        normal_velocity = relative_velocity.dot_product(normal)
        """
        Scalar projection of the relative velocity onto the
        collision normal (m/s).

        represents the relative velocity for the entities 
        approaching or separating from each other.

        normal_velocity < 0 : entities are approaching each other
        normal_velocity = 0 : no relative movement along the normal
        normal_velocity > 0 : entities are moving away from each other

        Note : The tangent of the relative velocity is ignored,
        since we are modeling frictionless collision
        """

        if normal_velocity >= 0: return

        #we want to make the objects with a smaller mass to be the ones bouncing back the most, so we take the inverse of their mass

        inverse_mass_first = (1 / first.mass if isinstance(first, MovableEntity) else 0.0)
        inverse_mass_second = (1 / second.mass if isinstance(second, MovableEntity) else 0.0)

        total_inverse_mass = inverse_mass_first + inverse_mass_second

        if total_inverse_mass == 0:return

        impulse_magnitude = (-(1 + restitution) * normal_velocity / total_inverse_mass)
        """
         Magnitude of the impulse required to resolve the collision (N*s, equivalent to kg*m/s)."""

        impulse = normal * impulse_magnitude
        """
        Impulse vector (N*s).

        Combines the direction of the collision, represented by
        the normal, with the magnitude of the required impulse.

        Note : An impulse represents a change in linear momentum:

        Formulae : J = m * change_in_velocity 
        Implementation : change_in_velocity = J / m
        """

        # we update the speed of both Entities

        if isinstance(first, MovableEntity):
            first.velocity -= impulse * inverse_mass_first

        if isinstance(second, MovableEntity):
            second.velocity += impulse * inverse_mass_second