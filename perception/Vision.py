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
        function that checks weather inside a specified world,
        a specified observer is able or not to see a specified target

        Special Quirk : enables to check a visibility without calling observe()

        :param world: the world in which the check is being made
        :param observer: the agents field of vision witch we are trying to reconstruct
        :param target: the entity of witch we want to know whether it is being seen or not by the observer
        :param vision_range: defines the observers visions length
        :param vision_width: defines how many degrees of vision the observer has
        :return: whether the observer is seeing the target or not
        """

        if observer.id == target.id: return False

        displacement: Vector3D = world.displacement( observer.position, target.position )
        distance: float = displacement.magnitude()

        if distance > vision_range: return False

        minimum_alignment: float = cos(radians(vision_width / 2))

        return Vision.is_within_fov(
            observer.orientation,
            displacement,
            distance,
            minimum_alignment
        )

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

        minimum_alignment: float = cos(radians(vision_width / 2))
        range_squared: float = vision_range ** 2

        for entity in world.get_entities():

            if entity.id == observer.id: continue

            displacement: Vector3D = world.displacement( observer.position, entity.position )
            distance_squared: float = displacement.magnitude_squared()

            if distance_squared > range_squared: continue

            distance: float = distance_squared ** 0.5

            if not Vision.is_within_fov(
                    observer.orientation,
                    displacement,
                    distance,
                    minimum_alignment
            ): continue

            observation = VisualObservation(
                entity_id=entity.id,
                entity_type=type(entity).__name__,
                displacement=displacement,
                distance=distance,
                radius=entity.radius
            )

            observations.append(observation)

        return observations

    @staticmethod
    def is_within_fov(orientation : Vector3D, displacement : Vector3D, distance : float, minimum_alignment : float ) -> bool:
        """
        fov = Field Of View

        Determines weather a displacement falls into the range of view of the
        observer using previously calculated geometric information.

        Unlike can_see(), this method does not check the
        observer's identity or maximum visual range.


        :param displacement: the provided displacement between the observer and the target
        :param orientation: the orientation of the observer in relation to the displacement
        :param distance: magnitude of the displacement

        :param minimum_alignment: minimum cosine similarity required for the target to fall within the angular field of vision

        :return: True if the target falls into the view of the observer, False otherwise
        """

        if distance == 0: return True

        alignment: float = orientation.dot_product( displacement ) / distance

        return alignment >= minimum_alignment