from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameSummary(str, Enum):
    """The finding classification of the recommendation."""

    UNDERPROVISIONED = "Underprovisioned"
    OVERPROVISIONED = "Overprovisioned"
    OPTIMIZED = "Optimized"
    NOT_OPTIMIZED = "NotOptimized"

    __str__ = str.__str__


NameSummaryOrStr: TypeAlias = Annotated[NameSummary | str, open_enum_validator(NameSummary)]
