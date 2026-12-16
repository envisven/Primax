from typing import ValuesView

from entities.Entity import Entity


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
