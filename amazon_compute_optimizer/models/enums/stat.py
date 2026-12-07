from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Stat(str, Enum):
    """The statistic of the projected metrics."""

    MAXIMUM = "Maximum"
    AVERAGE = "Average"

    __str__ = str.__str__


StatOrStr: TypeAlias = Annotated[Stat | str, open_enum_validator(Stat)]
