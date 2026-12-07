from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RecommendedActionFilter(SdkBaseModel):
    name: str
    """The name of the filter field to apply."""

    values: list[str]
    """List of filter values to match against the specified filter name. Used to narrow down recommended actions based
    on specific criteria."""


class RecommendedActionFilterDict(TypedDict):
    name: str
    values: list[str]
