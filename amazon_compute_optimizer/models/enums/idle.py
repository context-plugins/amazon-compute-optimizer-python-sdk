from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Idle(str, Enum):
    """Describes if an Amazon EC2 instance is idle."""

    TRUE = "True"
    FALSE = "False"

    __str__ = str.__str__


IdleOrStr: TypeAlias = Annotated[Idle | str, open_enum_validator(Idle)]
