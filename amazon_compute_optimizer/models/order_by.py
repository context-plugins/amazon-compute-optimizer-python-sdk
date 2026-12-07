from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dimension import DimensionOrStr
from .enums.order import OrderOrStr


class OrderBy(SdkBaseModel):
    dimension: Optional[DimensionOrStr] = UNSET
    """The dimension values to sort the recommendations."""

    order: Optional[OrderOrStr] = UNSET
    """The order to sort the recommendations."""


class OrderByDict(TypedDict):
    dimension: NotRequired[DimensionOrStr]
    order: NotRequired[OrderOrStr]
