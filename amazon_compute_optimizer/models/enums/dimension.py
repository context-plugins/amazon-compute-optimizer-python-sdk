from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Dimension(str, Enum):
    """The dimension values to sort the recommendations."""

    SAVINGS_VALUE = "SavingsValue"
    SAVINGS_VALUE_AFTER_DISCOUNT = "SavingsValueAfterDiscount"

    __str__ = str.__str__


DimensionOrStr: TypeAlias = Annotated[Dimension | str, open_enum_validator(Dimension)]
