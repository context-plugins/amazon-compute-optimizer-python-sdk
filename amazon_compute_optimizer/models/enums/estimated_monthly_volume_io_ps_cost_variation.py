from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EstimatedMonthlyVolumeIoPsCostVariation(str, Enum):
    """The projected level of variation in monthly I/O costs for the DB storage recommendation option."""

    NONE = "None"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


EstimatedMonthlyVolumeIoPsCostVariationOrStr: TypeAlias = Annotated[
    EstimatedMonthlyVolumeIoPsCostVariation | str, open_enum_validator(EstimatedMonthlyVolumeIoPsCostVariation)
]
