from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomationEventFilter(SdkBaseModel):
    name: str
    """The name of the filter to apply."""

    values: list[str]
    """The values to use for the specified filter."""


class AutomationEventFilterDict(TypedDict):
    name: str
    values: list[str]
