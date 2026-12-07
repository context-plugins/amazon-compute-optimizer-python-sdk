from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentInstancePerformanceRisk(str, Enum):
    """The performance risk for the current DB instance."""

    VERY_LOW = "VeryLow"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


CurrentInstancePerformanceRiskOrStr: TypeAlias = Annotated[
    CurrentInstancePerformanceRisk | str, open_enum_validator(CurrentInstancePerformanceRisk)
]
