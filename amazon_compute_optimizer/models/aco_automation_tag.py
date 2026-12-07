from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcoAutomationTag(SdkBaseModel):
    key: str
    """The tag key, which can be up to 128 characters long."""

    value: str
    """The tag value, which can be up to 256 characters long."""


class AcoAutomationTagDict(TypedDict):
    key: str
    value: str
