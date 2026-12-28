from cognition.Action import Action

from entities.MovableEntity import MovableEntity
from entities.Resource import Resource
from geometry.Vector3D import Vector3D
from perception.VisualObservation import VisualObservation


class Agent(MovableEntity):
    """
    Represents an MovableEntity within the simulation,
    capable of movement and that requires energy to sustain itself
    """

    def __init__(self, position: Vector3D, radius: float, mass: float = 1.0, max_energy: float = 100.0, max_hydration: float = 100.0) -> None:
        super().__init__(position, radius, mass)

        if max_energy <= 0: raise ValueError("Maximum energy must be positive")
        if max_hydration <= 0: raise ValueError("Maximum hydration must be positive")

        self.max_energy: float = max_energy
        """
        Represents the maximum amount of energy that the Agent can hold.
        It cant be negative
        """

        self.energy: float = max_energy
        """
        Represents the current energy reserves of the Agent.
        It cant be negative
        """

        self.max_hydration : float = max_hydration
        """
        Represents the maximum amount of hydration that the Agent can hold.
        It cant be negative
        """

        self.hydration: float = max_hydration
        """
        Represents the current hydration of the Agent.
        It cant be negative
        """


        self.age: float = 0.0
        """
        Total time the organism has been alive (measured in seconds)
        It cant be negative
        """

        self.orientation: Vector3D = Vector3D(1, 0, 0)
        """
        Normalized vector ( meaning its magnitude is 1 ).
        It represents the direction towards witch the agent is looking.

        Independent of its velocity and acceleration.
        """

        self.visual_observations: list[VisualObservation] = []
        """
        Contains the last acquired visual information by the agent
        """

    def is_alive(self) -> bool:
        """
        Determines whether the organism is alive.
        :return: True if the organism has remaining energy & hydration,False otherwise.
        """
        return self.energy > 0 and self.hydration > 0


    #ENERGY

    def consume_energy(self, amount: float) -> None:
        """
        Reduces the energy of the entity by the specified amount.
        Note : energy cannot be negative

        :param amount: amount of energy consumed
        """

        if amount < 0:
            raise ValueError("Energy consumption cannot be negative")

        self.energy = max(0.0, self.energy - amount)

    def restore_energy(self, amount: float) -> None:
        """
        Restores the energy of the entity by the specified amount.

        Energy cannot exceed its maximum storage capacity.
        Dead organisms cannot restore energy.

        :param amount: amount of energy restored
        """

        if amount < 0:
            raise ValueError("Energy restoration cannot be negative")

        if not self.is_alive():  #because that means its dead
            return

        self.energy = min(self.max_energy, self.energy + amount)

    #HYDRATION

    def consume_hydration(self, amount: float) -> None:
        """
        Reduces the hydration of the entity by the specified amount.
        Note : hydration cannot be negative

        :param amount: amount of hydration consumed
        """

        if amount < 0:
            raise ValueError("Hydration consumption cannot be negative")

        self.hydration = max(0.0, self.hydration - amount)

    def restore_hydration(self, amount: float) -> None:
        """
        Restores the hydration of the entity by the specified amount.

        Hydration cannot exceed its maximum storage capacity.
        Dead organisms cannot restore hydration.

        :param amount: amount of hydration restored
        """

        if amount < 0:
            raise ValueError("Hydration restoration cannot be negative")

        if not self.is_alive():  # because that means its dead
            return

        self.hydration = min(self.max_hydration, self.hydration + amount)



    #============

    def update_biology( self, dt: float, basal_metabolic_rate: float, movement_energy_cost: float,
                        basal_hydration_rate: float, movement_hydration_cost: float) -> None:
        """
        Updates the energy and hydration metric of the agent
        accounting for base consumption and movement-related consumption.

        :param dt: relation of how much real time a simulation step equals to
        :param basal_metabolic_rate: energy consumed per second at rest
        :param movement_energy_cost: energy consumed per unit of distance
        :param basal_hydration_rate: hydration consumed per second at rest
        :param movement_hydration_cost: hydration consumed per unit of distance
        """

        if not self.is_alive(): return

        self.age += dt

        speed: float = self.velocity.magnitude()
        """
        the length of the velocity or the speed of the displacement
        """

        distance: float = speed * dt

        energy_consumption: float = ( basal_metabolic_rate * dt + movement_energy_cost * distance)
        hydration_consumption: float = ( basal_hydration_rate * dt + movement_hydration_cost * distance)

        self.consume_energy(energy_consumption)
        self.consume_hydration(hydration_consumption)

    def feed(self, resource: Resource) -> float:
        """
       Acquires energy from a resource,
       it cant exceed the available amount of that resource or
       the maximum storage the entity is capable of storing

       Dead agents cannot feed

       :param resource: resource being consumed
       :return: actual amount of energy acquired
        """

        if not self.is_alive(): return 0.0

        missing_energy: float = self.max_energy - self.energy

        acquired_energy: float = resource.extract_energy(missing_energy)

        self.restore_energy(acquired_energy)

        return acquired_energy

    def look_towards(self, direction: Vector3D) -> None:
        """
        Changes the orientation the agent is looking towards.

        :param direction: desired visual orientation
        """

        if not self.is_alive(): return

        magnitude: float = direction.magnitude()

        if magnitude == 0: return

        self.orientation = direction * (1 / magnitude)


    #displacement related functions

    def move(self, direction: Vector3D, intensity: float, max_acceleration: float) -> None:
        """
        Generates a force in the requested direction
        (potentially enabling the Agent to move through space).

        :param direction: desired movement direction
        :param intensity: proportion of maximum acceleration
                          to apply, between 0 and 1
        :param max_acceleration: maximum Agent acceleration
        """

        if not 0.0 <= intensity <= 1.0: raise ValueError("Intensity must be between 0 and 1")
        if not self.is_alive(): return

        magnitude: float = direction.magnitude()

        if magnitude == 0: return

        force: Vector3D = direction * ( intensity * max_acceleration * self.mass / magnitude )

        self.apply_force(force)

    def stop_movement(self, dt: float, max_deceleration: float) -> None:
        """
        makes the agent stop moving

        Formulae : F = -(a * m / ||v||) * v

        F = force
        a = acceleration
        m = agents mass
        ||v|| = speed vectors module

        v = vector that represents speed

        :param dt: amount of time that passes after each step
        :param max_deceleration: maximum deceleration that the agent can perform
        """

        if dt <= 0 or max_deceleration < 0: raise ValueError("Invalid braking parameters")
        if not self.is_alive(): return

        speed: float = self.velocity.magnitude()

        if speed == 0: return

        deceleration: float = min(max_deceleration, speed / dt)

        force: Vector3D = self.velocity * ( -deceleration * self.mass / speed)

        self.apply_force(force)

    def limit_speed(self, max_speed: float) -> None:
        """
        restricts the speed at witch the given agent can move
        :param max_speed: the maximum speed of the given agent
        """

        if max_speed < 0: raise ValueError("Maximum speed cannot be negative")

        speed_squared: float = self.velocity.magnitude_squared()

        if speed_squared > max_speed ** 2:
            speed: float = speed_squared ** 0.5

            self.velocity = self.velocity * (max_speed / speed)
            """
            the current speed of the entity after capping it to max_speed
            """


            #normalizing makes the magnitude turn 1, multiplied by max_speed (as a sort of scalar) its magnitude becomes max_speed

            # note :  v / ||v|| * max_speed equals v * max_speed / ||v||, this way we can avoid building an intermediate vector

    def execute_action(
            self,
            action: Action,
            dt: float,
            max_acceleration: float, max_deceleration: float) -> None:
        """
        Translates a cognitive decision into physical actions.

        :param action: intended actions of the agent
        :param dt: simulation time step_
        :param max_acceleration: maximum voluntary acceleration
        :param max_deceleration: maximum voluntary deceleration
        """

        if not self.is_alive(): return

        self.look_towards(action.look_direction)

        if action.brake:

            self.stop_movement(
                dt=dt,
                max_deceleration=max_deceleration
            )

        else:

            self.move(
                direction=action.movement_direction,
                intensity=action.movement_intensity,
                max_acceleration=max_acceleration
            )
















