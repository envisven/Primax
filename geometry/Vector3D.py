from __future__ import annotations

import math
from dataclasses import dataclass

@dataclass
class Vector3D:
    """
    a simple vector containing x, y, and z components,
    it enables several mathematical operations
    """
    x: float;"""value representing the x axis of the vector"""
    y: float;"""value representing the y axis of the vector"""
    z: float;"""value representing the z axis of the vector"""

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

        It equals math.sqrt(math.pow(self.x, 2) + math.pow(self.y, 2) + math.pow(self.z, 2))
        :return: the magnitude of the vector as a scalar
        """
        return math.sqrt(self.magnitude_squared())


    def normalize(self) -> Vector3D:
        """
        normalizes the vector, preserving its direction while changing its magnitude to 1
        :return: the normalized vector
        """
        magnitude = self.magnitude()

        if magnitude == 0:
            raise ValueError("Cannot normalize a zero vector")

        return self.__mul__(1 / magnitude)

    def dot_product(self, other: Vector3D) -> float:
        """
        Functionality : takes two vectors and returns a scalar that represents the difference in angle
                        (if both vectors have been normalized its value will be between 1 and -1)

        Note : it doesn't care about vector length, only about direction

        :param other: another vector
        :return: a scalar
        """
        return (self.x * other.x) + (self.y * other.y) + (self.z * other.z)

    def cross_product(self, other: Vector3D) -> Vector3D:
        """
        Calculates the cross product of two vectors.

        Returns a vector perpendicular to both original vectors,
        or a zero vector if they are linearly dependent.

        :param other: another vector
        :return: a new Vector3D object
        """
        return Vector3D(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )

    def distance_to(self, other: Vector3D) -> float:
        """
        calculates the distance between two vectors using the Euclidean distance formula for three dimensions
        (witch is a generalization of the Pythagorean theorem)

        euclidian distance:
            d(A,B)=sqrt((b_x - a_x)^2+(b_y - a_y)^2+(b_z - a_z)^2)

        internally it does:
            math.sqrt((self.x * other.x)**2 - (self.y * other.y)**2 - (self.z * other.z)**2)

        :param other:
        :return: a scalar representing the distance between two vectors
        """

        return (self - other).magnitude()

    def magnitude_squared(self) -> float:
        """
        Returns the squared magnitude of the vector
        without calculating its square root.

        Equals to sqrt(vector3D.magnitude())
        """
        return self.x ** 2 + self.y ** 2 + self.z ** 2