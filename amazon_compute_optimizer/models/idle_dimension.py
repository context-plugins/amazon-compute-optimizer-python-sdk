from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdleDimension(SdkBaseModel):
    key: Optional[str] = UNSET
    """The name of the dimension key."""

    values: Optional[list[str]] = UNSET
    """The value of the dimension."""


class IdleDimensionDict(TypedDict):
    key: NotRequired[str]
    values: NotRequired[list[str]]
