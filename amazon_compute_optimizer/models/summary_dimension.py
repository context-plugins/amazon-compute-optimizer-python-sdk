from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SummaryDimension(SdkBaseModel):
    key: str
    """The dimension key used for categorizing summary data."""

    value: str
    """The specific value for this dimension key used in the summary grouping."""


class SummaryDimensionDict(TypedDict):
    key: str
    value: str
