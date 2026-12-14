from constraint.Constraint import Constraint


class NonNegative(Constraint):
    """
    Indicates that the annotated attribute must be bigger or equal to  0.
    """
    @staticmethod
    def validate(name: str, value: float):
        if not value >= 0:
            raise ValueError(f"{name} must be bigger or equal to 0")