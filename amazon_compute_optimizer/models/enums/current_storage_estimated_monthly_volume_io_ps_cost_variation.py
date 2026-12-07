from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentStorageEstimatedMonthlyVolumeIoPsCostVariation(str, Enum):
    """The level of variation in monthly I/O costs for the current DB storage configuration."""

    NONE = "None"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


CurrentStorageEstimatedMonthlyVolumeIoPsCostVariationOrStr: TypeAlias = Annotated[
    CurrentStorageEstimatedMonthlyVolumeIoPsCostVariation | str,
    open_enum_validator(CurrentStorageEstimatedMonthlyVolumeIoPsCostVariation),
]
