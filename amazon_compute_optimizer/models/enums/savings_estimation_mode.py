from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsEstimationMode(str, Enum):
    """The mode used to calculate savings, either BeforeDiscount or AfterDiscount."""

    BEFORE_DISCOUNT = "BeforeDiscount"
    AFTER_DISCOUNT = "AfterDiscount"

    __str__ = str.__str__


SavingsEstimationModeOrStr: TypeAlias = Annotated[
    SavingsEstimationMode | str, open_enum_validator(SavingsEstimationMode)
]
