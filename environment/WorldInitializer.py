from random import Random

from simulation.Config import Config
from environment.World import World
from entities.Agent import Agent
from entities.Resource import Resource
from geometry.Vector3D import Vector3D


class WorldInitializer:
    """
    Initializes a simulation
    It generates the initial resources and agents
    """


    def __init__(self, config: Config):
        self.config = config
        self.random = Random(config.seed)   #this way we can re-construct the same environment several times, by using the same seed

    def random_position(self, world: World) -> Vector3D:
        """
        Generates a random position in a three-dimensional space,
        accounting for the specified words size constraints
        :param world:
        :return: a random Vector3D object
        """
        return Vector3D( self.random.random() * world.width, self.random.random() * world.height, 0.0 )


    def populate(self, world: World) -> None:
        """
        initializes the specified World object with the amount of
        resources and agents specified in WorldInitializer.config

        :param world: the World object to witch the new instances will be added to
        """

        #initializing agents
        for _ in range(self.config.initial_agent_count):

            agent = Agent(
                position=self.random_position(world),
                radius=self.config.agent_radius,
                mass=self.config.agent_mass,
                max_energy=self.config.agent_max_energy
            )

            world.add_entity(agent)

        #initializing resources
        for _ in range(self.config.initial_resource_count):
            resource = Resource(
                position=self.random_position(world),
                radius=self.config.resource_radius,
                energy=self.config.resource_energy
            )

            world.add_entity(resource)