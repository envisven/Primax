from Config import Config
from SimulationState import SimulationState
from entities.MovableEntity import MovableEntity
from CollisionResolver import CollisionResolver
from entities.Agent import Agent

class SimulationEngine:
    """
    determines how the state of the simulation evolves over time
    """

    def __init__(self, config : Config, state : SimulationState):
        self.config = config
        """
        Stores a reference to the configuration object. 
        Whenever the engine needs to know a simulation parameter, 
        it accesses this object.
        """
        self.state = state
        """
        Stores a reference to the current simulation state.
        """

    def step(self) -> None:
        """
        advances the simulation by one step
        updates the current time inside the simulation, it equals
        to the already updated self.state.currentStep * self.config.dt

        """
        self.update_entities()
        self.update_biology()
        self.resolve_collisions()

        self.state.currentStep += 1
        self.state.currentTime = self.state.currentStep * self.config.dt

    def update_entities(self) -> None:
        """
        it goes over each of the entities that are inside the simulation,
        and if they are a MovableEntity, it updates them
        """
        for entity in self.state.world.get_entities():
            if isinstance(entity, MovableEntity):
                entity.update(self.config.dt)
                self.state.world.enforce_boundaries(entity)

    def resolve_collisions(self) -> None:
        """
        detects and resolves collisions between entities
        corrects their velocity & positions
        """

        world = self.state.world

        for first, second in world.get_collisions():

            if not world.collides(first, second): #it's a redundant check
                continue

            CollisionResolver.resolve_velocity(world, first, second, restitution=self.config.restitution)
            CollisionResolver.resolve_position(world, first, second)


    def update_biology(self) -> None:
        """
        update the state of the entities inside the world
        """

        for entity in self.state.world.get_entities():
            if isinstance(entity, Agent):
                entity.update_biology(
                    dt = self.config.dt,
                    basal_metabolic_rate = self.config.basal_metabolic_rate,
                    movement_energy_cost = self.config.movement_energy_cost
                )

































