from constraint.Constraint import Constraint


class Positive(Constraint):
    """
    Indicates that the annotated attribute must be greater than 0.
    """
    @staticmethod
    def validate(name: str, value: float):
        if not value > 0:
            raise ValueError(f"{name} must be greater than 0")