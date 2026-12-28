from perception.Vision import Vision
from simulation.Config import Config
from simulation.SimulationState import SimulationState
from entities.MovableEntity import MovableEntity
from physics.CollisionResolver import CollisionResolver
from entities.Agent import Agent
from entities.Resource import Resource
from cognition.DecisionMaker import DecisionMaker
from entities.Entity import Entity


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
        self.remove_dead_agents()
        self.update_perception()
        self.update_cognition()
        self.update_entities()
        self.update_biology()
        self.remove_dead_agents()

        collisions = self.state.world.get_collisions()

        self.resolve_feeding(collisions)
        self.resolve_collisions(collisions)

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

                if isinstance(entity, Agent):
                    entity.limit_speed(self.config.agent_max_speed)
                self.state.world.enforce_boundaries(entity)

    def update_biology(self) -> None:
        """
        update the state of the entities inside the world, moving the simulation one step forward
        """

        for entity in self.state.world.get_entities():
            if isinstance(entity, Agent):
                entity.update_biology(
                    dt=self.config.dt,
                    basal_metabolic_rate=self.config.basal_metabolic_rate,
                    movement_energy_cost=self.config.movement_energy_cost,
                    basal_hydration_rate=self.config.basal_hydration_rate,
                    movement_hydration_cost=self.config.movement_hydration_cost
                )

    def update_perception(self) -> None:
        """
        updates the visual information
        available for each agent
        """

        world = self.state.world

        for entity in world.get_entities():

            if isinstance(entity, Agent) and entity.is_alive():
                entity.visual_observations = Vision.observe(
                    world=world,
                    observer=entity,
                    vision_range=self.config.agent_vision_range,
                    vision_width=self.config.agent_vision_width
                )

    def update_cognition(self) -> None:

        for entity in self.state.world.get_entities():

            if isinstance(entity, Agent) and entity.is_alive():
                action = DecisionMaker.decide(
                    observations=entity.visual_observations,
                    orientation=entity.orientation,
                    dt=self.config.dt
                )

                entity.execute_action(
                    action=action,
                    dt=self.config.dt,
                    max_acceleration=self.config.agent_max_acceleration,
                    max_deceleration=self.config.agent_max_deceleration
                )

    def resolve_collisions(self, collisions: list[tuple[Entity, Entity]]) -> None:
        """
        detects and resolves collisions between entities
        corrects their velocity & positions
        """

        world = self.state.world

        for first, second in collisions:
            #we don't want Resource to behave like an obstacle
            if isinstance(first, Resource) or isinstance(second, Resource): continue

            if not world.collides(first, second): #revalidates positions after previously correcting the positions
                continue

            CollisionResolver.resolve_velocity(world, first, second, restitution=self.config.restitution)
            CollisionResolver.resolve_position(world, first, second)

    def resolve_feeding(self, collisions: list[tuple[Entity, Entity]]) -> None:
        """
        Allows Agent-s to consume resources with witch that they have a physical contact

        Removes depleted resources from the world.
        """

        world = self.state.world

        for first, second in collisions:

            if isinstance(first, Agent) and isinstance(second, Resource):
                first.feed(second)

            elif isinstance(second, Agent) and isinstance(first, Resource):
                second.feed(first)

        #first we sort out the resources that have been depleted
        depleted_resources: list[Resource] = [entity for entity in world.get_entities() if isinstance(entity, Resource) and entity.is_depleted()]

        #then we remove them from the world
        for resource in depleted_resources:
            world.remove_entity(resource)

    def remove_dead_agents(self) -> None:
        """
        removes agents that have exhausted their energy reserves
        """

        world = self.state.world

        #first we get a list of the current dead_agents
        dead_agents : list[Agent] = [
            entity for entity in world.get_entities()
            if isinstance(entity, Agent) and not entity.is_alive()]

        #then we remove the entities from the world
        for agent in dead_agents:
            world.remove_entity(agent)

































