from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CurrentPerformanceRiskRatings(SdkBaseModel):
    high: Optional[int] = UNSET
    """A count of the applicable resource types with a high performance risk rating."""

    medium: Optional[int] = UNSET
    """A count of the applicable resource types with a medium performance risk rating."""

    low: Optional[int] = UNSET
    """A count of the applicable resource types with a low performance risk rating."""

    very_low: Optional[int] = Field(default=UNSET, alias="veryLow")
    """A count of the applicable resource types with a very low performance risk rating."""


class CurrentPerformanceRiskRatingsDict(TypedDict):
    high: NotRequired[int]
    medium: NotRequired[int]
    low: NotRequired[int]
    very_low: NotRequired[int]
