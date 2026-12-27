from math import cos, sin, radians

from cognition.Action import Action
from geometry.Vector3D import Vector3D
from perception.VisualObservation import VisualObservation


class DecisionMaker:

    @staticmethod
    def decide(
            observations: list[VisualObservation],
            orientation: Vector3D,
            dt: float
    ) -> Action:

        resources = [
            observation for observation in observations
            if observation.entity_type == "Resource"
        ]

        if resources:

            closest = min(
                resources,
                key=lambda resource: resource.distance
            )

            return Action(
                movement_direction=closest.displacement,
                movement_intensity=1.0,
                look_direction=closest.displacement
            )

        angle = radians(15.0) * dt

        direction = Vector3D(
            orientation.x * cos(angle) - orientation.y * sin(angle),
            orientation.x * sin(angle) + orientation.y * cos(angle),
            0.0
        )

        return Action(
            movement_direction=direction,
            movement_intensity=0.5,
            look_direction=direction
        )