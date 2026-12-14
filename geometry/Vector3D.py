from __future__ import annotations

import math
from dataclasses import dataclass



@dataclass
class Vector3D:
    x: float
    y: float
    z: float

    def __add__(self, other: Vector3D) -> Vector3D:
        """
        adds two vectors together
        :param other: another vector
        :return: a newVector3D object
        """
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)


    def __sub__(self, other: Vector3D) -> Vector3D:
        """
        subtracts one vector from another
        :param other:  vector
        :return: a new Vector3D object
        """
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, scalar : float) -> Vector3D:
        """
        multiplies every vector component by a scalar
        :param scalar: a value that must be a float | int
        :return: a new Vector3D object
        """
        return Vector3D(self.x * scalar, self.y * scalar, self.z * scalar)

    def __rmul__(self, scalar : float) -> Vector3D:
        """
        multiplies every vector component by a scalar
        :param scalar: a value that must be a float | int
        :return: a new Vector3D object
        """
        return self.__mul__(scalar)

    def magnitude(self) -> float:
        """
        Calculates the Euclidean length of the vector.
               n
        sqrt ( ∑ xi^2)
               i = 1
        :return: the magnitude of the vector as a scalar
        """
        return math.sqrt(math.pow(self.x, 2) + math.pow(self.y, 2) + math.pow(self.z, 2))