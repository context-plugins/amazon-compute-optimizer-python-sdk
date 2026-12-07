from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameIdleSummary(str, Enum):
    """The name of the finding group for the idle resources."""

    IDLE = "Idle"
    UNATTACHED = "Unattached"
    UNUSED = "Unused"

    __str__ = str.__str__


NameIdleSummaryOrStr: TypeAlias = Annotated[NameIdleSummary | str, open_enum_validator(NameIdleSummary)]
