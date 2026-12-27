from dataclasses import dataclass
from geometry.Vector3D import Vector3D


@dataclass
class Action:

    movement_direction: Vector3D
    movement_intensity: float
    look_direction: Vector3D
    brake: bool = False