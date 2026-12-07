from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_idle_summary import NameIdleSummaryOrStr


class IdleSummary(SdkBaseModel):
    name: Optional[NameIdleSummaryOrStr] = UNSET
    """The name of the finding group for the idle resources."""

    value: Optional[float] = UNSET
    """The count of idle resources in the finding group."""


class IdleSummaryDict(TypedDict):
    name: NotRequired[NameIdleSummaryOrStr]
    value: NotRequired[float]
