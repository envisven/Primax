
from typing import Annotated, get_type_hints, get_args, get_origin
from dataclasses import is_dataclass
from functools import wraps

from constraint.Constraint import Constraint


class Validator:
    """
    retrieves attributes and identifies constraint-s
    """

    @staticmethod
    def validate(obj):

        annotations = get_type_hints(type(obj), include_extras=True)
        """
        returns the name associated with its type annotation, not its value
        """

        for name, annotation in annotations.items():

            if get_origin(annotation) is Annotated: #determines weather a annotation uses Annotated

                metadata = get_args(annotation)[1:]
                """
                returns a tuple where each element is a type associated with the given value
                example:
                    argument[0] -> float
                    argument[1] -> Positive
                """
                for constraint in metadata:

                    if isinstance(constraint, type) and issubclass(constraint, Constraint):
                        #isinstance(constraint, type) checks weather its a class
                        #issubclass(constraint, constraint) checks weather it's a constraint, and if yes, it calls its implementation

                        #the idea is to combine reflection and polymorphism

                        constraint.validate(name, getattr(obj, name))





def validate(cls):
    """
    Receives a dataclass and enforces constraint derived constraints on its variables
    :param cls:
    :raise ValueError: if the provided cls is not a dataclass
    """

    if not is_dataclass(cls):
        raise ValueError("the provided class " + cls.__name__ + " is not a dataclass, @Validate can only validate dataclass.")

    func_constructor = cls.__init__

    @wraps(func_constructor)
    def new_constructor(self, *args, **kwargs):
        func_constructor(self, *args, **kwargs)

        """
        *args collects positional arguments into a tuple
        **kwargs collects keyword arguments into a dict  (also called keyword / named arguments)
        
        ex. new_constructor(10, 20, y = 5, z = 1)
        *args returns (10, 20)  (therefore a tuple)
        **kwargs returns {"y" : 5, "z" : 1} (therefore a dict)
        """

        Validator.validate(self)

    cls.__init__ = new_constructor

    return cls
