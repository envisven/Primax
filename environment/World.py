from entities.MovableEntity import MovableEntity
from geometry.Vector3D import Vector3D
from entities.Entity import Entity
from itertools import (combinations,    # generates pairs inside a collection
                       product,         # generates pairs between two collections
                       chain            # enables to go over several iterables sequential-ly
                       )


class World:


    def __init__(self, width: int, height: int):
        self.width: int = width
        self.height: int = height
        self.entities : dict[int, Entity] = {}


    def add_entity(self, entity: Entity) -> None:
        """
        adds a new entity to the world
        :param entity:
        """
        self.entities[entity.id] = entity

    def remove_entity(self, entity: Entity) -> None:
        """
        removes a specific entity from the world
        :param entity:
        :raises KeyError: submitted entity for removal was not present in the world
        """
        self.entities.pop(entity.id)

    def get_entities(self) :
        """
        :return: returns all the entities in the world (an empty list if the world was empty)
        """
        return self.entities.values()

    def get_entity(self, id: int) -> Entity | None:
        """
        :param id: identifier of the requested entity
        :return: return the requested entity or None if not found
        """
        return self.entities.get(id)

    def enforce_boundaries(self, entity: Entity) -> None:
        """
        Checks for entities that are crossing a world boundary
        it makes them reappear on the opposite side
         -> it also preserves their displacement.

        :param entity: entity whose position must be constrained
        """
        entity.position.x %= self.width
        entity.position.y %= self.height

    def displacement(self, origin: Vector3D, target: Vector3D) -> Vector3D:
        """
        Calculates the shortest displacement between two positions.

        Note : It accounts for the boundaries of the world.
        (two positions may be near even though they are on opposite edges of the map
        as going straight in one direction makes the entity reappear on the other side)

        :param origin: starting position
        :param target: destination position
        :return: the shortest displacement vector
        """
        dx = target.x - origin.x
        dy = target.y - origin.y
        dz = target.z - origin.z

        dx -= self.width * round(dx / self.width)
        dy -= self.height * round(dy / self.height)
        #for now, we ignore dz as we are only using dx, dy for now

        """
        example:
                imagine the world was 100u wide and the original displacement was 96u
                dx = 96 - 100 * round(96 / 100)
                dx = 96 - 100 = -4 (which indicates that traveling in the opposite direction is shorter)
                
        """

        return Vector3D(dx, dy, dz)

    def distance(self, origin: Vector3D, target: Vector3D) -> float:
        """
        Calculates the shortest distance between two positions within the periodic world.

        :param origin: starting position
        :param target: destination position
        :return: the shortest distance as a scalar
        """
        return self.displacement(origin, target).magnitude()

    def collides(self, first: Entity, second: Entity) -> bool:
        """
        Determines whether two spherical entities overlap
        or touch, accounting for world boundaries.

        :param first: first entity
        :param second: second entity
        :return: True if the entities collide, False otherwise
        """
        displacement = self.displacement(first.position, second.position)
        radius = first.radius + second.radius

        return displacement.magnitude_squared() < radius ** 2

    def get_collisions(self) -> list[tuple[Entity, Entity]]:
        """
        Identifies all pairs of colliding entities in the world
        from witch at list one of the members is a movable entity.
        Each pair is evaluated once.

        :return: list of pairs of colliding entities
        """
        movable : list[MovableEntity] = []
        immovable : list[Entity] = []

        for entity in self.entities.values():
            if isinstance(entity, MovableEntity):
                movable.append(entity)
            else:
                immovable.append(entity)

        pairs = chain(combinations(movable, 2), product(movable, immovable))

        # we will only order the pairs that collide

        order: dict[int, int] = { entity_id: index for index, entity_id in enumerate(self.entities) }

        collisions: list[tuple[Entity, Entity]] = []

        for first, second in pairs:

            if not self.collides(first, second): continue

            if order[first.id] > order[second.id]:
                first, second = second, first

            collisions.append((first, second))

        collisions.sort( key=lambda pair: ( order[pair[0].id], order[pair[1].id]) )

        return collisions
