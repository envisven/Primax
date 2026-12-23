from math import cos, radians

from environment.World import World
from entities.Agent import Agent
from entities.Entity import Entity
from geometry.Vector3D import Vector3D
from perception.VisualObservation import VisualObservation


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
        """
        function that checks wether inside a specified world,
        a specified observer is able or not to see a specified target

        :param world: the world in which the check is being made
        :param observer: the agents field of vision witch we are trying to reconstruct
        :param target: the entity of witch we want to know whether it is being seen or not by the observer
        :param vision_range: defines the observers visions length
        :param vision_width: defines how many degrees of vision the observer has
        :return: whether the observer is seeing the target or not
        """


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

    @staticmethod
    def observe(
            world: World,
            observer: Agent,
            vision_range: float, vision_width: float) -> list[VisualObservation]:
        """
        Checks for a specified agent in a specified world, witch entities it can visually perceive.
        It returns the results as a list of visual observations instead of the entities themselves.

        :param world: the world in which the check is being made
        :param observer: the agents field of vision witch we are trying to reconstruct
        :param vision_range: defines the observers visions length
        :param vision_width: defines how many degrees of vision the observer has
        :return:
        """

        observations: list[VisualObservation] = []

        for entity in world.get_entities():

            if not Vision.can_see( world, observer, entity, vision_range, vision_width ): continue

            displacement: Vector3D = world.displacement( observer.position, entity.position)

            observation = VisualObservation(
                entity_id=entity.id,
                entity_type=type(entity).__name__,
                displacement=displacement,
                distance=displacement.magnitude(),
                radius=entity.radius
            )

            observations.append(observation)

        return observations