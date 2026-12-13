
from abc import ABC as AbstractClass, abstractmethod


class Constraint(AbstractClass):

    @staticmethod
    @abstractmethod
    def validate(name: str, value: float):
        pass