from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_reason_code_summary import NameReasonCodeSummaryOrStr


class ReasonCodeSummary(SdkBaseModel):
    name: Optional[NameReasonCodeSummaryOrStr] = UNSET
    """The name of the finding reason code."""

    value: Optional[float] = UNSET
    """The value of the finding reason code summary."""


class ReasonCodeSummaryDict(TypedDict):
    name: NotRequired[NameReasonCodeSummaryOrStr]
    value: NotRequired[float]
