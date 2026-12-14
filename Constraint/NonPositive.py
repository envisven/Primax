from Constraint.Constraint import Constraint


class NonPositive(Constraint):
    """
    Indicates that the annotated attribute must be smaller or equal to  0.
    """
    @staticmethod
    def validate(name: str, value: float):
        if not value <= 0:
            raise ValueError(f"{name} must be smaller or equal to 0")