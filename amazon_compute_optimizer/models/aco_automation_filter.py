from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcoAutomationFilter(SdkBaseModel):
    name: str
    """The name of the filter field to apply."""

    values: list[str]
    """The list of values to filter by for the specified filter field."""


class AcoAutomationFilterDict(TypedDict):
    name: str
    values: list[str]
