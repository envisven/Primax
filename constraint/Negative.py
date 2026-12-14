from Constraint.Constraint import Constraint


class Negative(Constraint):
    """
    Indicates that the annotated attribute must be smaller than 0.
    """
    @staticmethod
    def validate(name: str, value: float):
        if not value < 0:
            raise ValueError(f"{name} must be smaller than 0")