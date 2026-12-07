from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategy(str, Enum):
    """Describes the allocation strategy that the EC2 Auto Scaling group uses. This field is only available for EC2 Auto
    Scaling groups with mixed instance types."""

    PRIORITIZED = "Prioritized"
    LOWEST_PRICE = "LowestPrice"

    __str__ = str.__str__


AllocationStrategyOrStr: TypeAlias = Annotated[AllocationStrategy | str, open_enum_validator(AllocationStrategy)]
