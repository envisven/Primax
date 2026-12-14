from constraint.Constraint import Constraint


class Probability(Constraint):
    """
    Indicates that the annotated attribute must be between 0 and 1.
    """
    @staticmethod
    def validate(name: str, value: float):
        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1")