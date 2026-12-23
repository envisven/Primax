from dataclasses import dataclass
from geometry.Vector3D import Vector3D


@dataclass
class VisualObservation:
    """
    Represents the visual information acquired
    by an agent about a detected entity.
    """

    entity_id: int
    """
    Identifier of the perceived entity.
    """

    entity_type: str
    """
    Visually recognized category of the entity.
    """

    displacement: Vector3D
    """
    Relative displacement between the observer
    and the perceived entity.
    """

    distance: float
    """
    Perceived distance to the entity (m).
    """

    radius: float
    """
    Perceived physical radius of the entity (m).
    """