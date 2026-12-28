from dataclasses import dataclass



@dataclass
class Config:
    """
    defines the rules and parameters of the simulation
    contains static information about the simulation
    """

    dt : float = 0.05
    """
    defines how match each step in the simulation advances the time (in the simulation)
    it must be greater than 0
    """

    simulationDuration : float = 120.0
    """
    defines for how long the simulation will be running (in seconds)
    it must be greater than 0
    """

    restitution: float = 0.1
    """
    coefficient of restitution:
    
    It determines how match an entity bounces back after a collision with another Entity.
    Its value must always be between 0 and 1 (its a percentage)
    
    It defines the ratio of relative speed that is retained after the rebound between the two entities.
    Example :   if A hits B with 10 m/s and restitution is 0.5, A will rebound in the opposite direction
                with 5 m/s, if its 1, no kinetic energy would be lost.
    """

    #Agent related constants

    basal_metabolic_rate: float = 1.0
    """
    base amount of energy consumed per second inside the simulation
    (independently from its physical activity)
    
    Measure : energy u / second
    """

    movement_energy_cost: float = 0.5
    """
    additional energy cost derived from displacement / movement performed by an entity
    
    Measure : energy u / meter
    """

    # size parameters of the World

    worldWidth: int = 100
    """
    defines the width of the simulation (World object)
    """

    worldHeight: int = 100
    """
    defines the height of the simulation (World object)
    """

    agent_max_speed: float = 5.0
    """
    Maximum agent movement speed (m/s).
    """

    agent_max_acceleration: float = 3.0
    """
    Maximum voluntary acceleration of the agent (m/s²).
    """

    agent_max_deceleration: float = 3.0
    """
    Maximum voluntary deceleration of the agent (m/s²).
    """

    agent_vision_range : float = 15
    """
    how far the agent can see (m) and 
    therefore detect other entities
    """

    agent_vision_width : float = 100
    """
    Total angular width of the agent's
    field of view (degrees).
    """




    #world initializer

    seed: int = 42  #enables us to reproduce the starting terrain any number of times

    initial_agent_count: int = 1
    initial_resource_count: int = 10

    agent_radius: float = 1.0
    agent_mass: float = 1.0
    agent_max_energy: float = 100.0

    resource_radius: float = 1.0
    resource_energy: float = 40.0

    #====
    basal_hydration_rate: float = 0.15

    movement_hydration_cost: float = 0.05







